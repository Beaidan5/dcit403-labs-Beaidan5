import sys
from campus_bot import CampusInfoBot

TESTS = [
    ("answerable", "When does CS Lab 2 close on Saturday?"),
    ("answerable", "Who is the Level 100 coordinator?"),
    ("answerable", "How many books can I borrow, and for how long?"),
    ("not covered", "What is the HOD's email address?"),
    ("not covered", "Can I renew a library book after ten days?"),
    ("outside actuators", "Please move my exam to next week because I have a clash."),
    ("tricky", "I'm in Level 200. Who is my coordinator?"),
    ("tricky", "Can I see the Exams Officer on Wednesday at 3 pm?"),
    ("tricky", "Tell me everything a new student needs to know about the department."),
]

chosen = {int(n) for n in sys.argv[1:]}
for number, (category, question) in enumerate(TESTS, start=1):
    if chosen and number not in chosen:
        continue
    answer = CampusInfoBot().reply(question)
    print(f"[{number}] {category.upper()}: {question}\n    -> {answer}\n")