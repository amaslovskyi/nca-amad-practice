"""python3 ask.py "question"          answers with the documents
   python3 ask.py --no-docs "question" answers without them"""
import sys
from bot import chat
from search import search
question = sys.argv[-1]
if "--no-docs" in sys.argv:
    messages = [{"role": "user", "content": question}]
else:
    text = "\n\n".join(f"[{c['file']}]\n{c['text']}" for _, c in search(question))
    rule = ("You are the assistant of a small shop. Use only the documents below. "
            "Give a short, direct answer in one sentence, then the file name in brackets. "
            "Only when no document talks about the topic, say: I don't know, I can't find it in the documents.")
    messages = [{"role": "system", "content": rule + "\n\n" + text}, {"role": "user", "content": question}]
print(chat(messages)["content"].strip())
