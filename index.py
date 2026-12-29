"""Cut the documents by headings, embed each chunk, and save the index."""
import json, pathlib, re
from bot import embed
chunks = []
for f in sorted(pathlib.Path("docs").glob("*.md")):
    for part in re.split(r"(?m)^(?=# )", f.read_text()):
        if part.strip():
            chunks.append({"file": f.name, "text": part.strip()})
for c, v in zip(chunks, embed([c["text"] for c in chunks], "search_document")):
    c["vector"] = v
pathlib.Path("index.json").write_text(json.dumps(chunks))
for c in chunks:
    print(c["file"], "|", c["text"].splitlines()[0], "|", [round(x, 2) for x in c["vector"][:4]], "...")
