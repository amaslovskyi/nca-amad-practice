"""Long shop rules in the system prompt, then short questions. python3 cache.py model"""
import json, sys, time
from bot import post
from speed import LONG
model, n = sys.argv[1], int(time.time())  # a new number for each test, so an older run cannot help

def first_word(rules, question):
    t = time.time()
    for line in post("chat", {"model": model, "think": False, "options": {"temperature": 0, "seed": 1, "num_predict": 60, "num_ctx": 8192},
                              "messages": [{"role": "system", "content": rules}, {"role": "user", "content": question}]}):
        if json.loads(line)["message"]["content"]: return time.time() - t

first_word("Be friendly.", "Hi")  # load the model first
for name, start, question in [("question 1", "Rules", "Why do shoes get wet?"), ("question 2", "Rules", "How do I clean boots?"),
                              ("question 3", "Rules", "What is a sneaker?"), ("question 4", "Rules", "Can I run in boots?"),
                              ("new first word", "Guide", "What is a sneaker?")]:
    print(f"{name:20}{first_word(f'{start} {n}. ' + LONG, question):>7.2f}s to the first token", flush=True)
