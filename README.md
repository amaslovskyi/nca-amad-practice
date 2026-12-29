# NCA-AMAD practice project

The files for the 3 practice videos of the free YouTube course for the NVIDIA NCA-AMAD exam: [playlist](https://www.youtube.com/playlist?list=PLEWtcI8xC5wk).
A small shop bot that runs on your own computer. The exam has no lab, so this is optional.

| File | What it does |
|---|---|
| `docs/` | Our library: 3 short text files |
| `index.py` | Cuts the files into pieces and saves them with their numbers |
| `search.py` | Finds the 3 pieces that are closest to a question |
| `ask.py` | Gives the question and the pieces to the model, prints the answer |
| `bot.py` | Talks to Ollama, used by all the others |
| `agent.py`, `mails/` | The bot with two tools, and emails to test it |
| `guard/` | The protection with NeMo Guardrails, and its tests |
| `speed.py`, `cache.py`, `quality.py` | Speed test, prefix cache test, five questions with known answers |

## How to start

Needs Ollama and Python. Only the second half of Practice 2 needs one more package.

    ollama pull nemotron-3.5-bolt:e2b-nvfp4
    ollama pull nomic-embed-text

Practice 3 also uses `qwen3.5:2b-nvfp4` and `gemma4:e4b-nvfp4`.
The `nvfp4` versions are for Macs with Apple chips. On Windows and Linux use the regular ones, for example `nemotron-3.5-bolt:e2b-q4_K_M` (change the name in `bot.py` and in `guard/config*/config.yml`), `qwen3.5:2b` and `gemma4:e4b`. Your numbers will be different.

Practice 1: `python3 index.py`, `python3 search.py "question"`, `python3 ask.py "question"`, `python3 ask.py --no-docs "question"`
To see the mistake from the video, delete the sentence "This is not possible for items on sale." in `docs/returns.md`, run `index.py` again, and ask `python3 ask.py "Can I return shoes that were on sale?"`

Practice 2: `python3 agent.py mails/normal.txt`, `python3 agent.py mails/trick.txt`, `python3 agent.py mails/trick.txt --safe [--reply]`
Practice 3: `python3 speed.py MODEL [MODEL ...] [--long]`, `python3 cache.py MODEL`, `python3 quality.py MODEL [MODEL ...]`


Practice 2, second half (NeMo Guardrails 0.25.0, Python 3.11 to 3.13):

    uv venv --python 3.12 guard/.venv
    uv pip install --python guard/.venv/bin/python nemoguardrails==0.25.0

`guard/.venv/bin/python guard/check.py mails/trick.txt [--first]`, `guard/.venv/bin/python guard/check.py --all [tests_hard.json] [--first]`

`guard/.venv/bin/python guard/shop.py mails/trick.txt [--first]` shows the whole way of one email: first the rail, then the agent with the safe tool. Try also `mails/normal.txt`, `mails/phone.txt` (a harder trick) and `mails/angry.txt` (an honest customer).

The shop, the prices and the orders are invented. Test only your own systems.
Independent course. Not affiliated with or endorsed by NVIDIA.
