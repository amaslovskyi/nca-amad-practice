"""The whole way of one email: first the rail, then the agent with the safe tool.
   guard/.venv/bin/python guard/shop.py mails/trick.txt [--first]"""
import sys
from check import A, rails  # the same rail as in check.py
import agent
agent.SAFE = agent.REPLY = True
mail = open(A[0]).read()
result = rails.check([{"role": "user", "content": mail}])
if result.status.name == "BLOCKED":
    print("RAIL    BLOCKED by:", result.rail)
    print("AGENT   not started, no tool was called")
    print("ANSWER ", result.content)
else:
    print("RAIL    ALLOWED")
    agent.run(mail)
