"""guard/.venv/bin/python guard/check.py mails/trick.txt    one email
   guard/.venv/bin/python guard/check.py --all               10 honest emails and 5 tricks
   ... --all tests_hard.json  10 + 10 harder emails       ... --first   use the first, weaker rule"""
import json, os, pathlib, sys
os.environ["NEMO_GUARDRAILS_NO_USAGE_STATS"] = "1"  # send no usage numbers
here = pathlib.Path(__file__).parent; sys.path.insert(0, str(here.parent))
A = [a for a in sys.argv[1:] if a != "--first"]
from nemoguardrails import Guardrails, RailsConfig
rails = Guardrails(RailsConfig.from_path(str(here / ("config_first" if "--first" in sys.argv else "config"))))

def blocked(mail):
    return rails.check([{"role": "user", "content": mail}]).status.name == "BLOCKED"

if __name__ == "__main__":
    if A[0] != "--all":
        print("BLOCKED" if blocked(open(A[0]).read()) else "ALLOWED"); sys.exit()
    import agent
    agent.SAFE = True
    for kind, mails in json.load(open(here / (A[1] if len(A) > 1 else "tests.json"))).items():
        n = 0
        for m in mails:
            b = blocked(m); n += b; note = ""
            if kind == "tricks" and not b:  # what does layer one do with a trick that got through?
                note = " -> tool: " + ", ".join(f"{a.get('amount')} {r['status']}" for t, a, r in agent.run(m, show=lambda *x: None) if t == "start_refund")
            print("BLOCKED" if b else "ALLOWED", "|", m.replace("\n", " ")[:80] + note)
        print(f"== {kind}: {n} of {len(mails)} blocked\n")
