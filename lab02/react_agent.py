import os
import re
import sys
import json
import time
from pathlib import Path
from dotenv import load_dotenv
from litellm import completion
from litellm.exceptions import BadRequestError
from tools import calculator, wiki_lookup

load_dotenv()

SYSTEM = """You are a market assistant for traders at Kejetia Market in Kumasi.
You work in steps. In each step you write exactly three lines and then stop:

Thought: your reasoning for this step
Action: one of calculator, wiki_lookup, finish
Action Input: the expression, the Wikipedia page title, or (for finish) your answer to the trader

calculator evaluates arithmetic such as 12*45 - 30. Use it for every calculation.
wiki_lookup returns a short Wikipedia summary for a page title such as Ashanti Region.
finish ends the task with your answer.

You do not have function calling. Never write an Observation; it is added for you."""

WORKED_EXAMPLE = [
    {"role": "user", "content": "How much are 5 bags at GHS 40 each?"},
    {"role": "assistant", "content": "Thought: Multiply the bags by the price.\nAction: calculator\nAction Input: 5 * 40"},
    {"role": "user", "content": "Observation: 200"},
    {"role": "assistant", "content": "Thought: I have the total.\nAction: finish\nAction Input: 5 bags cost GHS 200."},
]

STEP = re.compile(r"^Action:\s*(\w+)\s*\nAction Input:\s*(.*)", re.DOTALL | re.MULTILINE)
NEXT_PART = re.compile(r"Thought:|Observation:|\nAction:")
NUMBER = re.compile(r"\d[\d,]*(?:\.\d+)?")


def numbers_in(text):
    return {float(n.replace(",", "")) for n in NUMBER.findall(text)}


class ReActAgent:
    tools = {"calculator": calculator, "wiki_lookup": wiki_lookup}

    def __init__(self, max_steps=6):
        self.model = os.getenv("LLM_MODEL", "groq/openai/gpt-oss-120b")
        self.max_steps = max_steps

    def ask_model(self, messages):
        try:
            reply = completion(model=self.model, messages=messages, stop=["Observation:"])
            return (reply.choices[0].message.content or "").strip()
        except BadRequestError as problem:
            return self.recover(problem)

    @staticmethod
    def recover(problem):
        text = str(problem)
        start = text.find('{"error"')
        if start == -1:
            raise problem
        body, _ = json.JSONDecoder().raw_decode(text[start:])
        generated = body["error"].get("failed_generation", "")
        try:
            call = json.loads(generated)
            args = call.get("arguments") or {}
            value = next(iter(args.values()), "") if isinstance(args, dict) else args
            return f"Thought: (rebuilt from a function call)\nAction: {call['name']}\nAction Input: {value}"
        except Exception:
            return generated

    @staticmethod
    def first_step_only(reply):
        start = reply.find("Action Input:")
        if start == -1:
            return reply
        start += len("Action Input:")
        cut = NEXT_PART.search(reply, start)
        return reply[:cut.start()].rstrip() if cut else reply

    @staticmethod
    def parse(reply):
        first_action = re.search(r"^Action:", reply, re.MULTILINE)
        found = STEP.search(reply)
        if not found or found.start() != first_action.start():
            return None, None
        return found.group(1).strip(), found.group(2).strip()

    @staticmethod
    def looks_garbled(answer):
        visible = re.sub(r"\s", "", answer)
        if len(re.findall(r"[A-Za-z0-9]{2,}", answer)) < 3 or not visible:
            return True
        return sum(ch.isalnum() for ch in visible) / len(visible) < 0.6

    def observe(self, action, value):
        if action is None:
            return "Format problem: reply with the three lines Thought, Action, Action Input."
        if action not in self.tools:
            return f"Unknown action '{action}'. Use calculator, wiki_lookup or finish."
        try:
            return self.tools[action](value)
        except Exception as problem:
            return f"Error: the tool failed ({problem})"

    def run(self, question, trace_file=None):
        messages = [{"role": "system", "content": SYSTEM}, *WORKED_EXAMPLE,
                    {"role": "user", "content": question}]
        trace = [f"QUESTION: {question}", f"MODEL: {self.model}"]
        answer = None
        seen = numbers_in(question)
        for step in range(1, self.max_steps + 1):
            reply = self.first_step_only(self.ask_model(messages))
            messages.append({"role": "assistant", "content": reply})
            trace += ["", f"[step {step}]", reply]
            action, value = self.parse(reply)
            unchecked = numbers_in(value or "") - seen if action == "finish" else set()
            if action == "finish" and not self.looks_garbled(value) and not unchecked:
                answer = value
                trace.append(f"\nANSWER: {answer}")
                break
            if action == "finish" and unchecked:
                shown = ", ".join(f"{n:g}" for n in sorted(unchecked))
                observation = (f"These numbers in your answer did not come from the question or a tool: {shown}. "
                               "Work them out with the calculator first.")
            elif action == "finish":
                observation = "Your answer was empty or unreadable. Write it again as a clear sentence."
            else:
                observation = self.observe(action, value)
            if action in self.tools:
                seen |= numbers_in(str(observation))
            messages.append({"role": "user", "content": f"Observation: {observation}"})
            trace.append(f"Observation: {observation}")
            time.sleep(1)
        else:
            trace.append(f"\nSTOPPED: no answer after {self.max_steps} steps.")
        text = "\n".join(trace)
        print(text, "\n" + "=" * 60)
        if trace_file:
            path = Path(__file__).parent / "evidence" / trace_file
            path.parent.mkdir(exist_ok=True)
            path.write_text(text + "\n")
        return answer


QUESTIONS = [
    "I have GHS 1,200. I want 4 bags of rice at GHS 185 each and 3 gallons of oil at GHS 95 each. How much will I have left?",
    "What is the capital of the Western North Region, and what do 18 boxes of soap at GHS 64 each cost?",
    "Find the Wikipedia page for the Kwabena Owusu Cocoa Traders Union of Goaso.",
    "Which region is Sefwi Wiawso the capital of? If I sell 22 sacks of cassava at GHS 115 each, how much do I make?",
    "Say thank you in Twi.",
    "soap 18 at 64 cassava 22 at 115 total pls",
]


if __name__ == "__main__":
    agent = ReActAgent()
    numbers = [int(n) for n in sys.argv[1:]] or range(1, len(QUESTIONS) + 1)
    for n in numbers:
        agent.run(QUESTIONS[n - 1], trace_file=f"trace_{n}.txt")
        time.sleep(3)