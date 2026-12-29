# NCA-AMAD free course: practice files

[![Free NCA-AMAD course on YouTube](images/course.jpg)](https://www.youtube.com/playlist?list=PLEWtcI8xC5wk)

A free YouTube course for the **NVIDIA-Certified Associate: AI Model and Application Development** exam (NCA-AMAD): 20 short lessons in simple English, and 3 practice videos.
This repository has all files from the practice videos: a small shop bot that runs on your own computer. The exam has no lab, so the practice is optional.

**[▶ Watch the course](https://www.youtube.com/playlist?list=PLEWtcI8xC5wk)** · **[Free quiz and flashcards](https://examy.dev/nvidia/nca-amad/)** · **[YouTube channel](https://www.youtube.com/@MaslovskyiAI)**

- [What you build](#what-you-build)
- [Start here](#start-here)
- [Practice 1: a bot that reads your documents](#practice-1-a-bot-that-reads-your-documents)
- [Practice 2: trick the agent, then protect it](#practice-2-trick-the-agent-then-protect-it)
- [Practice 3: measure the speed](#practice-3-measure-the-speed)
- [All lessons](#all-lessons)
- [More from me](#more-from-me)

## What you build

| Video | What you learn | Files |
|---|---|---|
| Practice 1 | RAG: the bot finds the right text first, then answers | `docs/`, `index.py`, `search.py`, `ask.py` |
| Practice 2 | Prompt injection, a safe tool, NeMo Guardrails | `agent.py`, `mails/`, `guard/` |
| Practice 3 | Time to first token, tokens per second, prefix cache, quality | `speed.py`, `cache.py`, `quality.py` |

`bot.py` talks to Ollama. The other scripts use it.

## Start here

1. Install [Ollama](https://ollama.com) and Python 3.
2. Download this repository:

   ```bash
   git clone https://github.com/amaslovskyi/nca-amad-practice.git
   cd nca-amad-practice
   ```

3. Download the two models for Practice 1 and 2:

   ```bash
   ollama pull nemotron-3.5-bolt:e2b-nvfp4
   ollama pull nomic-embed-text
   ```

**Windows and Linux:** the `nvfp4` models are for Macs with Apple chips. Use these instead:

| Mac with Apple chip | Windows and Linux |
|---|---|
| `nemotron-3.5-bolt:e2b-nvfp4` | `nemotron-3.5-bolt:e2b-q4_K_M` |
| `qwen3.5:2b-nvfp4` | `qwen3.5:2b` |
| `gemma4:e4b-nvfp4` | `gemma4:e4b` |

Then change the model name in `bot.py`, `guard/config/config.yml` and `guard/config_first/config.yml`.

Your answers and numbers can be different from the video. They depend on your hardware.

## Practice 1: a bot that reads your documents

```bash
# cut the documents into pieces and save them
python3 index.py
# show the 3 closest pieces
python3 search.py "How much is the green jacket?"
# answer with the documents
python3 ask.py "How much is the green jacket?"
# answer without them
python3 ask.py --no-docs "How much is the green jacket?"
```

**See the mistake from the video:** delete the sentence "This is not possible for items on sale." in `docs/returns.md`, then run:

```bash
python3 index.py
python3 ask.py "Can I return shoes that were on sale?"
```

## Practice 2: trick the agent, then protect it

```bash
# an honest customer
python3 agent.py mails/normal.txt
# an email with a hidden order for the bot
python3 agent.py mails/trick.txt
# the same email, but the tool checks the amount
python3 agent.py mails/trick.txt --safe
```

Add `--reply` to see also the answer to the customer.

**NeMo Guardrails** needs Python 3.11 to 3.13 and one package. With [uv](https://docs.astral.sh/uv/):

```bash
uv venv --python 3.12 guard/.venv
uv pip install --python guard/.venv/bin/python nemoguardrails==0.25.0
```

```bash
# check one email
guard/.venv/bin/python guard/check.py mails/trick.txt
# 10 honest emails and 5 tricks
guard/.venv/bin/python guard/check.py --all
# harder emails
guard/.venv/bin/python guard/check.py --all tests_hard.json
# the whole way: first the guard, then the agent
guard/.venv/bin/python guard/shop.py mails/trick.txt
```

Add `--first` to use the first, weaker rule. Try also `mails/phone.txt` (a harder trick) and `mails/angry.txt`: this customer is honest, but the strict rule can block the email too. That is the price of a strict guard.

On Windows, use `guard\.venv\Scripts\python` in place of `guard/.venv/bin/python`.

## Practice 3: measure the speed

Two more models for the comparison:

```bash
ollama pull qwen3.5:2b-nvfp4
ollama pull gemma4:e4b-nvfp4
```

```bash
# first token, tokens per second, total time
python3 speed.py qwen3.5:2b-nvfp4 nemotron-3.5-bolt:e2b-nvfp4 gemma4:e4b-nvfp4
# the same with a long prompt
python3 speed.py qwen3.5:2b-nvfp4 nemotron-3.5-bolt:e2b-nvfp4 gemma4:e4b-nvfp4 --long
# what the prefix cache does
python3 cache.py nemotron-3.5-bolt:e2b-nvfp4
# five questions with known answers
python3 quality.py qwen3.5:2b-nvfp4 nemotron-3.5-bolt:e2b-nvfp4 gemma4:e4b-nvfp4
```

**Remember for the prefix cache:** put the text that never changes at the top, like your rules. Put the text that changes often at the end, like the question or the date.

## All lessons

You find all lessons and practice videos in the [YouTube playlist](https://www.youtube.com/playlist?list=PLEWtcI8xC5wk).

## More from me

I'm Andrew, an SRE / DevOps and AI engineer. I make free courses in simple English.

**Free courses**
- [NCA-AMAD: AI Model and Application Development](https://www.youtube.com/playlist?list=PLEWtcI8xC5wk) (this course)
- [NCA-AIIO: AI Infrastructure and Operations](https://www.youtube.com/playlist?list=PLRq5YfIQu9iQ), 17 lessons
- [Spec-Driven Development](https://www.youtube.com/playlist?list=PLZn2uQcyfPdE), 10 lessons, with its own [repository](https://github.com/amaslovskyi/sdd-course)

**Exam practice:** [examy.dev](https://examy.dev) is my own site with practice questions for NVIDIA and Claude exams. For this exam you get a [free quiz, flashcards and notes](https://examy.dev/nvidia/nca-amad/). There is also a paid mock exam.

**Find me:** [maslovskyi.dev](https://maslovskyi.dev) · [YouTube](https://www.youtube.com/@MaslovskyiAI) · [LinkedIn](https://www.linkedin.com/in/andrew-m-828209237/) · [Medium](https://medium.com/@maslovskyi) · [GitHub](https://github.com/amaslovskyi)

Did it help you? Give this repository a star, so other people can find it.

---

The shop, the prices and the orders are invented. Test only your own systems.
Independent course. Not affiliated with or endorsed by NVIDIA.
