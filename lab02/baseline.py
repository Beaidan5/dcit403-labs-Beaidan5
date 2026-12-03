import os
from dotenv import load_dotenv
from litellm import completion

load_dotenv()

BUDGET = ("I have GHS 1,200. I want 4 bags of rice at GHS 185 each and "
          "3 gallons of oil at GHS 95 each. How much will I have left?")

checks = [("budget", BUDGET), ("budget", BUDGET), ("budget", BUDGET),
          ("fact", "What is the capital of the Western North Region of Ghana?"),
          ("fact", "Who founded Kejetia Market in Kumasi, and in what year?")]

for kind, question in checks:
    result = completion(model=os.getenv("LLM_MODEL"),
                        messages=[{"role": "user", "content": question}])
    print(f"### {kind}: {question}\n{result.choices[0].message.content}\n")