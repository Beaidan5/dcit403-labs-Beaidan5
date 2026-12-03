import os
import argparse
from dotenv import load_dotenv
from litellm import completion

load_dotenv()

parser = argparse.ArgumentParser(description="Send one question to the course model.")
parser.add_argument("--temp", type=float, default=0.0, help="sampling temperature")
options = parser.parse_args()

response = completion(
    model=os.getenv("LLM_MODEL"),
    temperature=options.temp,
    messages=[
        {"role": "system", "content": "You are a concise university tutor."},
        {"role": "user", "content": "In one sentence, what is an intelligent agent?"},
    ],
)

usage = response.usage
print(f"temperature {options.temp}: {response.choices[0].message.content}")
print(f"  prompt={usage.prompt_tokens}  completion={usage.completion_tokens}  total={usage.total_tokens}")