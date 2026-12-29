"""Small helpers for the practice videos. Only the Python standard library and Ollama."""
import json, time, urllib.request
# nvfp4 is the version for Macs. On Windows and Linux use nemotron-3.5-bolt:e2b-q4_K_M
CHAT, EMBED = "nemotron-3.5-bolt:e2b-nvfp4", "nomic-embed-text"

def post(path, data):
    r = urllib.request.Request("http://localhost:11434/api/" + path, json.dumps(data).encode(), {"Content-Type": "application/json"})
    return urllib.request.urlopen(r, timeout=300)

def embed(texts, kind):
    # nomic-embed-text wants a prefix: search_document for documents, search_query for questions
    return json.load(post("embed", {"model": EMBED, "input": [f"{kind}: {t}" for t in texts]}))["embeddings"]

def chat(messages, model=CHAT, **more):
    data = {"model": model, "messages": messages, "stream": False, "think": False, "options": {"temperature": 0, "seed": 1}, **more}
    return json.load(post("chat", data))["message"]
