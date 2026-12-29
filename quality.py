"""Five small questions with known answers. python3 quality.py model [model ...]"""
import re, sys
from bot import chat
TESTS = [("Shoes cost 80 dollars. They are 25% cheaper today. What is the price today? Answer with a number only.", r"\b60\b"),
         ("An order was sent on Friday and needs 3 working days (Monday to Friday). On which day does it arrive? Answer with one word.", r"(?i)wednesday"),
         ("Sort the message into one word, refund, delivery or other: 'Where is my package?'", r"(?i)^\W*delivery\W*$"),
         ("Return only JSON with the keys item and size: 'I want the black boots in size 42.'", r'"size"\s*:\s*"?42"?'),
         ("How many of these are shoes: boots, jacket, sneakers, belt, sandals? Answer with a number only.", r"^\W*3\W*$")]
for model in sys.argv[1:]:
    marks = []
    for q, good in TESTS:
        a = chat([{"role": "user", "content": q}], model=model)["content"].strip()
        marks.append("ok" if re.search(good, a) else "WRONG: " + a[:50].replace("\n", " "))
    print(f"{model:30}{marks.count('ok')}/5  ", " | ".join(marks))
