import os
from pathlib import Path
from dotenv import load_dotenv
from litellm import completion

load_dotenv()

RULES = """You are the Campus Info Bot for new Computer Science students.

How you are judged:
- Every fact you give must come from the DEPARTMENT FACTS. Never fill gaps with guesses.
- If the facts do not cover a question, say you do not have that information and name the
  office in the facts that deals with that topic. If none does, name the Department Secretariat.
- Keep every reply under 60 words. For broad questions, give the two or three most useful
  points and offer to tell the student more.
- Use the earlier conversation to understand words like "he", "she", "it" or "there".

What you can do:
- You can only reply in text. You cannot register students, book appointments, change marks
  or contact anyone. If asked, say so and say who can help.

DEPARTMENT FACTS:
{facts}"""


class CampusInfoBot:
    def __init__(self):
        self.model = os.getenv("LLM_MODEL", "groq/openai/gpt-oss-120b")
        facts = (Path(__file__).parent / "facts.md").read_text()
        self.messages = [{"role": "system", "content": RULES.format(facts=facts)}]

    def reply(self, text):
        self.messages.append({"role": "user", "content": text})
        try:
            result = completion(model=self.model, messages=self.messages, temperature=0)
        except Exception as problem:
            self.messages.pop()
            return f"Sorry, I could not reach the model ({problem})."
        answer = result.choices[0].message.content or ""
        self.messages.append({"role": "assistant", "content": answer})
        return answer


def run_chat():
    bot = CampusInfoBot()
    print("Campus Info Bot ready. Type 'exit' to leave.\n")
    while (text := input("> ").strip()).lower() != "exit":
        if text:
            print(bot.reply(text), "\n")
    print("Bye!")


if __name__ == "__main__":
    run_chat()