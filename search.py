"""Show the three chunks that are closest to the question."""
import json, math, sys
from bot import embed
def search(question, k=3):
    q = embed([question], "search_query")[0]
    cos = lambda a, b: sum(x * y for x, y in zip(a, b)) / math.hypot(*a) / math.hypot(*b)
    return sorted(((cos(q, c["vector"]), c) for c in json.load(open("index.json"))), key=lambda x: -x[0])[:k]
if __name__ == "__main__":
    for score, c in search(sys.argv[1]):
        print(f"{score:.2f}  {c['file']}  {c['text'].splitlines()[0]}")
