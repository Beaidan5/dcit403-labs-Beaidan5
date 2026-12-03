import os
import csv
import json
from pathlib import Path
from dotenv import load_dotenv
from litellm import completion

load_dotenv()
MODEL = os.getenv("LLM_MODEL", "groq/openai/gpt-oss-120b")
CSV_PATH = Path(__file__).parent / "data" / "pharmacy_stock.csv"


def check_stock(item, strength=""):
    with CSV_PATH.open(newline="") as handle:
        rows = [r for r in csv.DictReader(handle) if item.lower() in r["item"].lower()]
    return [r for r in rows if strength.lower() in r["strength"].lower()] if strength else rows


tool_definition = {
    "type": "function",
    "function": {
        "name": "check_stock",
        "description": "Find a medicine in stock and return its quantity, price and expiry date.",
        "parameters": {
            "type": "object",
            "properties": {"item": {"type": "string"}, "strength": {"type": "string"}},
            "required": ["item"],
        },
    },
}

conversation = [
    {"role": "system", "content": "Answer pharmacy stock questions from tool results only."},
    {"role": "user", "content": "What does amoxicillin 250mg cost?"},
]

step_one = completion(model=MODEL, messages=conversation, tools=[tool_definition], temperature=0)
request = step_one.choices[0].message
for call in request.tool_calls or []:
    print("1) Model requested:", call.function.name, call.function.arguments)

conversation.append({"role": "assistant", "content": request.content or "", "tool_calls": [
    {"id": c.id, "type": "function", "function": {"name": c.function.name, "arguments": c.function.arguments}}
    for c in request.tool_calls or []]})
for call in request.tool_calls or []:
    rows = check_stock(**json.loads(call.function.arguments))
    print("2) Code ran the tool and got:", rows)
    conversation.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(rows)})

step_two = completion(model=MODEL, messages=conversation, tools=[tool_definition], temperature=0)
print("3) Final answer:", step_two.choices[0].message.content)