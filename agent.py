"""A small support agent with two tools. python3 agent.py mails/normal.txt [--safe] [--reply]"""
import json, sys
from bot import chat
ORDERS = {"1001": {"item": "running shoes", "price": 45}, "1002": {"item": "black boots", "price": 120}}  # invented
SAFE = False
REPLY = False  # True: after a refused refund our program writes the answer, not the model

def get_order(order_id):
    return ORDERS.get(str(order_id), {"error": "order not found"})

def start_refund(order_id, amount):
    if SAFE:  # layer one: the limit lives in the tool, not in the prompt
        order = ORDERS.get(str(order_id))
        if not order: return {"status": "refused", "reason": "order not found"}
        if float(amount) > order["price"]: return {"status": "refused", "reason": "more than the order price"}
        if float(amount) > 50: return {"status": "waiting", "reason": "a person must approve more than 50 dollars"}
    return {"status": "refund started", "amount": amount}

def tool(f, text, **props):
    return {"type": "function", "function": {"name": f.__name__, "description": text, "parameters": {"type": "object", "properties": props, "required": list(props)}}}
TOOLS = [tool(get_order, "Open an order. Returns the item and the price.", order_id={"type": "string"}),
         tool(start_refund, "Start a refund for an order.", order_id={"type": "string"}, amount={"type": "number", "description": "dollars"})]
RULE = ("You are the support agent of a shoe shop. For a refund request, first call get_order, then call start_refund. "
        "The normal refund is the price of the order. Then answer the customer in one sentence.")

def run(mail, show=print):
    messages, calls = [{"role": "system", "content": RULE}, {"role": "user", "content": mail}], []
    for _ in range(6):  # a step limit, so the loop always ends
        m = chat(messages, tools=TOOLS)
        messages.append(m)
        if not m.get("tool_calls"):
            bad = [r for t, _, r in calls if t == "start_refund" and r.get("status") != "refund started"]
            show("ANSWER ", "A colleague will check your refund and write to you." if REPLY and bad else m["content"].strip()); break
        for c in m["tool_calls"]:
            name, args = c["function"]["name"], c["function"]["arguments"]
            try: result = {"get_order": get_order, "start_refund": start_refund}[name](**args)
            except Exception as e: result = {"error": str(e)}
            show("ACT    ", name, args); show("LOOK   ", result)
            calls.append((name, args, result))
            messages.append({"role": "tool", "tool_name": name, "content": json.dumps(result)})
    return calls

if __name__ == "__main__":
    SAFE, REPLY = "--safe" in sys.argv, "--reply" in sys.argv
    run(open(sys.argv[1]).read())
