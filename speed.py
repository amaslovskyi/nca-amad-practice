"""Time to first token, tokens per second and total time. python3 speed.py model [model ...] [--long]"""
import json, statistics, sys, time
from bot import post
QUESTION = "Explain in about 80 words why shoes get wet in the rain."
LONG = "Shop rule: be friendly, be short, and never promise a delivery date. " * 400
def run(model, prompt):
    t = time.time(); first = None
    for line in post("chat", {"model": model, "think": False, "messages": [{"role": "user", "content": prompt}], "options": {"temperature": 0, "seed": 1, "num_predict": 100, "num_ctx": 8192}}):
        d = json.loads(line)
        if first is None and d["message"]["content"]: first = time.time() - t
    return first, d["eval_count"] / (d["eval_duration"] / 1e9), time.time() - t
if __name__ == "__main__":
    print(f"{'model':30}{'first token':>12}{'tokens/s':>10}{'total':>9}")
    for model in [a for a in sys.argv[1:] if a != "--long"]:
        run(model, "Hi")  # the first call loads the model, so we do not count it
        # a new number at the start of each prompt, so the prefix cache cannot help, also not from an older run
        r = [run(model, f"Test {int(time.time())}{i}. " + (LONG if "--long" in sys.argv else "") + QUESTION) for i in range(5)]
        a, b, c = (statistics.median(x) for x in zip(*r))
        print(f"{model:30}{a:>11.2f}s{b:>10.0f}{c:>8.1f}s")
