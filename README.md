# Advanced Agentic AI & AI Agents with Generative AI — course repository

This repository is the single source of truth for the course: every command shown in class is here, character for character. If a slide and this README disagree, the README wins.

**Rule for the whole course: every Python command starts with `uv run`.** Never plain `python`, never `conda`. Have Anaconda? Keep it — it is never used and never touched. See `(base)` in your prompt? Ignore it.

**Start every session with `git pull` in this folder.**

---

## Session 9a — set up your machine (Windows, PowerShell)

Already have Git, VS Code or Python? Keep them: run the version check only and skip the install line. Everyone runs steps 2 and 4–8.

| # | Step | Command |
|---|---|---|
| 1 | Git — verify; install only if missing, then **close and reopen the terminal** | `git --version` · `winget install --id Git.Git -e` |
| 2 | Clone this repo into Documents — never into `C:\WINDOWS\system32` | `cd ~\Documents` · `git clone https://github.com/byruajit/adv-genai.git` · `cd adv-genai` · `code .` |
| 3 | uv — one line, then **close and reopen the terminal** (have uv? `uv self update`) | `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 \| iex"` then `uv self version` |
| 3b | Only if step 3 still says "not recognized" after reopening | `[Environment]::SetEnvironmentVariable('Path', $env:Path + ';' + $HOME + '\.local\bin', 'User')` → reopen |
| 4 | Python 3.12 via uv — everyone, even with Python or Anaconda installed | `uv python install 3.12` then `uv python list` |
| 5 | Install the pinned packages (VS Code terminal: Ctrl+`) | `uv sync` |
| 6 | Private config — paste **your own** Groq key as `API_KEY` (free: console.groq.com → API Keys → Create); do not touch `MODEL`; no quotes; no trailing space | `copy .env.example .env` · `notepad .env` |
| 7 | First LLM call — read the token line | `uv run python hello.py` |
| 8 | **Checkpoint** — show the lab assistant | `uv run pytest tests/test_setup.py` → `3 passed` |
| 9 | At home tonight | ollama.com → install → `ollama pull llama3.2:3b` (about 2 GB) |

Then open today's notebook: `uv run jupyter lab module01/s09a_first_call.ipynb` (it runs without a key; model cells print `skipped` until `.env` is right). Its own check: `uv run pytest tests/test_s09a.py` → `6 passed`.

### Mac / Linux differences
Step 1: `xcode-select --install` (Mac) or `sudo apt install git` (Ubuntu) · VS Code from code.visualstudio.com, then Command Palette → "Shell Command: Install code command in PATH" · Step 3: `curl -LsSf https://astral.sh/uv/install.sh | sh` · Step 6: `cp .env.example .env`. Everything else is identical.

### Switching to Ollama (rate limits, or private data)
In `.env`, put `#` in front of the three Groq lines and remove `#` from the three Ollama lines. No code changes. Switch back the same way.

---

## Session 9b — How LLMs work: tokens, cost, the context window, embeddings

| # | Step | Command |
|---|---|---|
| 1 | Get today's files (in the `adv-genai` folder, VS Code terminal) | `git pull` · `uv sync` |
| 2 | Optional, for the embeddings section (Ollama running) | `ollama pull nomic-embed-text` (about 270 MB) — without it the notebook uses the cached vectors in the repo |
| 3 | Pre-read (10 minutes) | `module01/reading_tokens.md` |
| 4 | Lab | `uv run jupyter lab module01/s09b_tokens.ipynb` |
| 5 | **Checkpoint** | `uv run pytest tests/test_s09b.py -rs` → `5 passed` (a skipped test is not a pass: `-rs` says why) |

The first time the notebook counts tokens, `tiktoken` downloads its dictionary file (about 3 MB) once; after that it works offline.

---

## Session 3 — Python essentials I: clean and mask a customer message

| # | Step | Command |
|---|---|---|
| 1 | Get today's files (in the `adv-genai` folder) | `git pull` |
| 2 | Copy the starter into your work repository | `copy starters\s03_clean_text.py mywork\clean_text.py` |
| 3 | Fill in the six function bodies in `mywork\clean_text.py` — Copilot off, names unchanged | `code mywork\clean_text.py` |
| 4 | **Checkpoint** (from the `adv-genai` folder) | `uv run pytest tests/test_s03.py` → `8 passed` |
| 5 | See it work, then save your work | `uv run python mywork\clean_text.py` · in `mywork`: `git add clean_text.py` · `git commit -m "Add text cleaning and masking"` · `git push` |

Mac / Linux: `cp starters/s03_clean_text.py mywork/clean_text.py`.

---

## Session 4 — Python essentials II: three customers at a loan counter

| # | Step | Command |
|---|---|---|
| 1 | Get today's files (in the `adv-genai` folder) | `git pull` |
| 2 | Copy the starter into your work repository | `copy starters\s04_loan_rules.py mywork\loan_rules.py` |
| 3 | Do the four builds in `mywork\loan_rules.py` — Copilot off, names unchanged. Stuck for two minutes? Read one hint in `starters\s04_hints.md` | `code mywork\loan_rules.py` |
| 4 | Check one build at a time (from the `adv-genai` folder) | `uv run pytest tests/test_s04.py -k build1` (then `build2`, `build3`, `build4`) |
| 5 | **Checkpoint**: everything | `uv run pytest tests/test_s04.py` → `8 passed` |
| 6 | See it work, then save your work | `uv run python mywork\loan_rules.py` · in `mywork`: `git add loan_rules.py` · `git commit -m "Add loan eligibility rules"` · `git push` |

Mac / Linux: `cp starters/s04_loan_rules.py mywork/loan_rules.py`.

**Practice after class** (three short exercises, easy to hard, each with its own test): `copy starters\s04_practice.py mywork\s04_practice.py`, then `uv run pytest tests/test_s04_practice.py -k easy` (then `medium`, `hard`).

---

## Session 4b — From functions to objects: Student, Classroom, BankAccount

| # | Step | Command |
|---|---|---|
| 1 | Get today's files (in the `adv-genai` folder) | `git pull` |
| 2 | Warm-up file, typed with the instructor (functions, then three students without a class) | `code mywork\warmup.py` · run after each step: `uv run python mywork\warmup.py` |
| 3 | The College classes, typed with the instructor — Copilot off | `code mywork\college.py` · `uv run python mywork\college.py` |
| 4 | **Check** the College code | `uv run pytest tests/test_s04b.py -k college` → `3 passed` |
| 5 | Your turn: copy the BankAccount starter, then do the four builds. Stuck for two minutes? Read one hint in `starters\s04b_hints.md` | `copy starters\s04b_bank.py mywork\bank.py` · `code mywork\bank.py` |
| 6 | Check one build at a time | `uv run pytest tests/test_s04b.py -k build1` (then `build2`, `build3`, `build4`) |
| 7 | **Checkpoint**: everything | `uv run pytest tests/test_s04b.py` → `9 passed` |
| 8 | See it work, then save your work (from inside `mywork`) | `uv run python mywork\bank.py` · `cd mywork` · `git add warmup.py college.py bank.py` · `git commit -m "Add functions warm-up, Student and BankAccount classes"` · `git push` |

Mac / Linux: `cp starters/s04b_bank.py mywork/bank.py`, and `/` instead of `\` in paths.

**Practice after class** (calculator, Employee, Course — easy to hard, each with its own test): `copy starters\s04b_practice.py mywork\s04b_practice.py`, then `uv run pytest tests/test_s04b_practice.py -k easy` (then `medium`, `hard`).

---

## Session 5 — Classes and project structure: the loanapp package

| # | Step | Command |
|---|---|---|
| 1 | Get today's files (in the `adv-genai` folder) | `git pull` |
| 2 | Copy the starter **folder** into your work repository | `Copy-Item -Recurse starters\s05_loanapp mywork\loanapp` |
| 3 | Fill in the bodies in `mywork\loanapp` (`__init__.py`, `products.py`, `config.py`) — Copilot off, names unchanged | `code mywork\loanapp` |
| 4 | **Checkpoint** (from the `adv-genai` folder) | `uv run pytest tests/test_s05.py` → `10 passed` |
| 5 | See it work, then save your work (both from inside `mywork`) | `uv run python -m loanapp.demo` · `git add loanapp` · `git commit -m "Add loanapp package"` · `git push` |

Mac / Linux: `cp -r starters/s05_loanapp mywork/loanapp`. Run step 2 once only: a second run puts the folder inside the first copy.

---

## Session 6 — JSON, HTTP and REST: our branch calls the head office

No starter file today: you build `mywork\head_office_client.py` from an empty file, line by line, in five steps.

| # | Step | Command |
|---|---|---|
| 1 | Get today's files (in the `adv-genai` folder) | `git pull` |
| 2 | Create your empty file and save it (Ctrl+S) | `code mywork\head_office_client.py` |
| 3 | In a **second terminal**, start the practice head office and leave it running | `uv run python tools\head_office.py` |
| 4 | After each step, run your file | `uv run python mywork\head_office_client.py` |
| 5 | Fell behind? Copy the file as it is at the end of that step (replaces yours) | `copy catchup\s06\step3.py mywork\head_office_client.py` (step1 to step5) |
| 6 | **Checkpoint** after step 5 (one step only: add `-k step3`) | `uv run pytest tests/test_s06.py` → `8 passed` |
| 7 | Save your work (inside `mywork`) | `git add head_office_client.py` · `git commit -m "Talk to the head office over HTTP"` · `git push` |

Mac / Linux: `cp catchup/s06/step3.py mywork/head_office_client.py`, and `/` instead of `\` in paths.

**An LLM call with no SDK** (uses your own `.env`): `uv run python starters\s06_raw_llm_call.py`.

**Practice after class** (status codes, a converter, pagination — easy to hard, each with its own test): `copy starters\s06_practice.py mywork\s06_practice.py`, then `uv run pytest tests/test_s06_practice.py -k easy` (then `medium`, `hard`).

---

## Session 7 — Async and Pydantic: check at the door, then ask together

No starter file today: you build `mywork\async_branch.py` from an empty file, line by line, in five steps.

| # | Step | Command |
|---|---|---|
| 1 | Get today's files (in the `adv-genai` folder) | `git pull` |
| 2 | Create your empty file and save it (Ctrl+S) | `code mywork\async_branch.py` |
| 3 | In a **second terminal**, start the head office in **slow mode** and leave it running (stop last week's copy first with Ctrl+C) | `uv run python tools\head_office.py --slow 1` |
| 4 | After each step, run your file | `uv run python mywork\async_branch.py` |
| 5 | Fell behind? Copy the file as it is at the end of that step (replaces yours) | `copy catchup\s07\step3.py mywork\async_branch.py` (step1 to step5) |
| 6 | **Checkpoint** after step 5 (one step only: add `-k step4`) | `uv run pytest tests/test_s07.py` → `8 passed` |
| 7 | Save your work (inside `mywork`) | `git add async_branch.py` · `git commit -m "Check applications and ask together"` · `git push` |

Mac / Linux: `cp catchup/s07/step3.py mywork/async_branch.py`, and `/` instead of `\` in paths.

**A prompt that allows `await`** (used in class): `uv run python -m asyncio`.

**Async with a real LLM** (uses your own `.env`; run it once, not in a loop): `uv run python starters\s07_llm_together.py`.

**Practice after class** (a Customer model, counting valid rows, fetching pages together — easy to hard): `copy starters\s07_practice.py mywork\s07_practice.py`, then `uv run pytest tests/test_s07_practice.py -k easy` (then `medium`, `hard`).

---

## Session 8 — APIs, Starlette and FastAPI: our branch becomes a service

No starter file today: you build `mywork\branch_api.py` from an empty file, line by line, in five steps.

| # | Step | Command |
|---|---|---|
| 1 | Get today's files and install FastAPI (in the `adv-genai` folder) | `git pull` then `uv sync` |
| 2 | Create your empty file and save it (Ctrl+S) | `code mywork\branch_api.py` |
| 3 | **Terminal A:** start the head office (normal speed) and leave it running | `uv run python tools\head_office.py` |
| 4 | **Terminal B:** from step 1 on, run your own server from inside `mywork` | `cd mywork` then `uv run uvicorn branch_api:app --reload --port 8008` |
| 5 | After each step: save, then try it in the browser | `http://127.0.0.1:8008/docs` |
| 6 | Fell behind? Copy the file as it is at the end of that step (replaces yours) | `copy catchup\s08\step3.py mywork\branch_api.py` (step1 to step5) |
| 7 | **Checkpoint** after step 5, in `adv-genai` (one step only: add `-k step3`) | `uv run pytest tests/test_s08.py` → `9 passed` |
| 8 | Save your work (inside `mywork`) | `git add branch_api.py` · `git commit -m "Branch API with FastAPI"` · `git push` |

Mac / Linux: `cp catchup/s08/step3.py mywork/branch_api.py`, and `/` instead of `\` in paths. If Windows asks whether Python may use the network, click **Allow**. Port busy? Use `--port 8010`.

**Starlette demo** (shown in class; run it yourself afterwards, from `adv-genai`): `uv run uvicorn s08_starlette_demo:app --app-dir starters --port 8007`, then open `http://127.0.0.1:8007/health`, `/rates/USD`, `/rates/XYZ` and `/docs` (Starlette alone has no docs page: 404). Read `starters\s08_starlette_demo.py` next to your own `branch_api.py`.

**Practice after class** (three small endpoints, easy to hard): `copy starters\s08_practice.py mywork\s08_practice.py`, then `uv run pytest tests/test_s08_practice.py -k easy` (then `medium`, `hard`).

---

## Session 13 — Structured output: our API asks an LLM

You continue in the file from Session 8, `mywork\branch_api.py`, and add one endpoint, `POST /classify`, in five steps. No new packages.

| # | Step | Command |
|---|---|---|
| 1 | Get today's files (in the `adv-genai` folder) | `git pull` |
| 2 | Check that your key still works | `uv run python hello.py` |
| 3 | No `branch_api.py` from Session 8? Take the finished one | `copy catchup\s13\step0.py mywork\branch_api.py` |
| 4 | **Terminal B:** start your server and leave it running | `cd mywork` then `uv run uvicorn branch_api:app --reload --port 8008` |
| 5 | Try each step in the browser | `http://127.0.0.1:8008/docs` → POST /classify |
| 6 | After step 4: watch a repair happen (uses a pretend LLM, nothing is sent to the internet) | `uv run python starters\s13_repair_demo.py` |
| 7 | Fell behind? Copy the file as it is at the end of that step (replaces yours) | `copy catchup\s13\step3.py mywork\branch_api.py` (step1 to step5) |
| 8 | **Checkpoint** after step 5, in `adv-genai` (one step only: add `-k step3`) | `uv run pytest tests/test_s13.py` → `9 passed` |
| 9 | Save your work | `cd mywork`, `git add branch_api.py`, `git commit -m "Add /classify with structured output"`, `git push`, `cd ..` |

The tests use a pretend LLM, so they need no internet and cost nothing. Your key stays in `.env`: never in code, in chat or on a shared screen. The head office is not needed in this session.

**Practice after class** (a mood endpoint, easy to hard): `copy starters\s13_practice.py mywork\s13_practice.py`, then `uv run pytest tests/test_s13_practice.py -k easy` (then `medium`, `hard`).


---

## Session 8b — An agent behind your API (a first taste of agents, taught after Session 13)

This class has its own folder and its own environment, so that nothing you have built so far changes. **Do steps 1 to 3 the day before**: step 3 downloads about 650 MB.

| # | Step | Command |
|---|---|---|
| 1 | Get the files (in the `adv-genai` folder) | `git pull` |
| 2 | Copy the lab folder into your own folder (PowerShell) | `Copy-Item -Recurse labs\s08b_agent_preview mywork\agent_preview` |
| 3 | Go into it and install (several minutes) | `cd mywork\agent_preview` then `uv sync` |
| 4 | Check the install | `uv run python -c "import crewai; print(crewai.__version__)"` |
| 5 | In class: create your empty file | `code crew_api.py` |
| 6 | Steps 1 to 3: run the crew from the terminal | `uv run python crew_api.py` |
| 7 | After step 3: see exactly what the crew sends to the LLM (pretend LLM, nothing leaves your computer) | `uv run python peek_inside.py` |
| 8 | Step 4: start the API, then open `http://127.0.0.1:8010/docs` | `uv run uvicorn crew_api:app --reload --port 8010` |
| 9 | Fell behind? | `copy catchup\step2.py crew_api.py` (step1 to step4) |
| 10 | **Checkpoint** | `uv run pytest` → `7 passed` |
| 11 | Save your work (inside `mywork\agent_preview`) | `git add crew_api.py pyproject.toml uv.lock .gitignore`, `git commit -m "A two-agent crew behind an API"`, `git push` |

Every command from step 3 on is run **inside `mywork\agent_preview`**. Your key is the same `.env` in `adv-genai`. Never add the `.venv` folder to Git: the `.gitignore` in the folder keeps it out. Command Prompt: `xcopy /E /I labs\s08b_agent_preview mywork\agent_preview`. Mac / Linux: `cp -r labs/s08b_agent_preview mywork/agent_preview`.


---

## Session 14 — Prompts that hold up

You continue with `mywork\branch_api.py` from Session 13. The prompt moves into a file, gets four versions, and a small script scores each one. No new packages.

| # | Step | Command |
|---|---|---|
| 1 | Get today's files (in the `adv-genai` folder) | `git pull` |
| 2 | Copy the eight labelled complaints into your folder | `copy starters\s14_cases.csv mywork\s14_cases.csv` |
| 3 | **Terminal B:** start your server and leave it running | `cd mywork` then `uv run uvicorn branch_api:app --reload --port 8008` |
| 4 | Score the prompt (inside `mywork`, after step 2 of the class) | `uv run python check_prompt.py` |
| 5 | Make a new prompt version (inside `mywork`) | `copy prompts\classify_v2.txt prompts\classify_v3.txt`, then change the file name in `branch_api.py` and save |
| 6 | Fell behind? Copy every file as it is at the end of that step (PowerShell, in `adv-genai`) | `Copy-Item -Recurse -Force catchup\s14\step3\* mywork\` (step1 to step5) |
| 7 | **Checkpoint** after step 5, in `adv-genai` | `uv run pytest tests/test_s14.py` → `9 passed` |
| 8 | Save your work | `cd mywork`, `git add branch_api.py check_prompt.py s14_cases.csv prompts`, `git commit -m "Prompt in a file, four versions, a check"`, `git push`, `cd ..` |

Command Prompt instead of PowerShell: `xcopy /E /Y catchup\s14\step3 mywork\`. Mac / Linux: `cp -r catchup/s14/step3/* mywork/`.

Saving a prompt `.txt` file does not restart the server: switch versions by changing the file name in `branch_api.py`. The real LLM answers the check, so scores differ a little between runs and between students.


---

## New joiners: catch-up 1 (how LLMs work)

For students who joined after Session 12. It covers Sessions 9 to 12 in one sitting, with no code to write. First run the setup check, then the demos, one at a time, from the `adv-genai` folder:

```powershell
uv sync
uv run pytest tests/test_setup.py          # 3 passed
uv run python starters/nj1_demos.py tokens
```

The other demos are `temperature`, `forget`, `remember`, `chat`, `cutoff`, `errors` and `model`. Each one is explained in the session; `starters/nj1_demos.py` lists them at the top.

## Git and your work repository (`mywork`)

You use two repositories, in two directions:

| Repository | Where | What you do there |
|---|---|---|
| **Course repository** (this one) | `Documents\adv-genai` | `git pull` at the start of every session. Never commit or push here. |
| **Your work repository** | `Documents\adv-genai\mywork` | Everything you build in class. `git add` → `git commit` → `git push` to **your own** GitHub. |

`mywork` sits inside this folder but is its own repository with its own history. This repository ignores it (`mywork/` is in `.gitignore`), so the two never mix.

**Set it up once** (Git identity first if this laptop has never committed: `git config --global user.name "Your Name"` and `git config --global user.email "you@example.com"`):

| # | Step | Command |
|---|---|---|
| 1 | On github.com create an **empty** repository (no README, no .gitignore), e.g. `adv-genai-work` | — |
| 2 | Create the folder and make it a repository | `cd ~\Documents\adv-genai` · `mkdir mywork` · `cd mywork` · `git init -b main` |
| 3 | First commit | create `notes.md` · `git add notes.md` · `git commit -m "Start my work repository"` |
| 4 | Link it to your GitHub repository and push | `git remote add origin https://github.com/<you>/adv-genai-work.git` · `git push -u origin main` |

The first push opens a browser window to sign in to GitHub once (Git Credential Manager). Already have `mywork` from an earlier session? Check with `git remote -v` inside it: if it lists your GitHub repository, you are done.

**Every session:** `git pull` in `adv-genai` · work inside `mywork` · end with `git add` → `git commit -m "..."` → `git push` inside `mywork`. Commands run from `mywork` still find the `.env` in `adv-genai`, because `load_dotenv()` searches parent folders; never create a second `.env` inside `mywork`.

**Secrets:** `.env` is in `.gitignore`, so `git add` ignores it. If a key ever reaches a commit it is public within minutes — revoke it in the Groq console and create a new one.

---

## Troubleshooting — the errors that cover almost everything

**`uv` is not recognized** — you did not reopen the terminal. Close every terminal (including VS Code's) and open again. Still failing → step 3b.

**401 invalid API key** — open `.env` (not `.env.example`). No quotes around the key, no trailing space, not the placeholder. If in doubt, create a new key in the Groq console and paste it again.

**Model not found (404)** — the pinned model was retired. Run `uv run python list_models.py` and tell the instructor; do not change `MODEL` on your own.

**429 rate limit** — the free tier was busy. Wait 30 seconds and run again; if it keeps happening, switch `.env` to Ollama.

**Ollama: model not found / connection refused** — not found → `ollama pull llama3.2:3b`. Connection refused → Ollama is not running: check the tray icon, or run `ollama serve` in a second terminal.

Also seen: a warning that `UV_NATIVE_TLS` is deprecated — harmless, ignore. `uv version` (no dashes) errors outside a project — use `uv self version`.

---

## Keys
You create your own free Groq key at console.groq.com. It lives in `.env` and nowhere else. If it ever appears in chat, code or a screenshot, revoke it in the console immediately and create a new one.

## Layout
```
hello.py                          Session 9a first call
list_models.py                    which models your key can use
tests/test_setup.py               Session 9a checkpoint (3 tests)
tests/test_s03.py                 Session 3 checkpoint: reads mywork/clean_text.py (8 tests)
starters/s03_clean_text.py        Session 3 starter: copy to mywork/clean_text.py
tests/test_s04.py                 Session 4 checkpoint: reads mywork/loan_rules.py (8 tests; -k build1 ... build4)
starters/s04_loan_rules.py        Session 4 starter: copy to mywork/loan_rules.py
starters/s04_hints.md             Session 4 hints: three levels for each build
tests/test_s04_practice.py        Session 4 practice: reads mywork/s04_practice.py (-k easy / medium / hard)
starters/s04_practice.py          Session 4 practice starter: copy to mywork/s04_practice.py
tests/test_s04b.py                Session 4b checkpoint: reads mywork/college.py and mywork/bank.py (9 tests; -k college, build1 ... build4)
starters/s04b_bank.py             Session 4b starter: copy to mywork/bank.py
starters/s04b_hints.md            Session 4b hints: three levels for each build
tests/test_s04b_practice.py       Session 4b practice: reads mywork/s04b_practice.py (-k easy / medium / hard)
starters/s04b_practice.py         Session 4b practice starter: copy to mywork/s04b_practice.py
tests/test_s05.py                 Session 5 checkpoint: reads the package mywork/loanapp (10 tests)
starters/s05_loanapp/             Session 5 starter folder: copy to mywork/loanapp
tools/head_office.py              Sessions 6-7 practice API ("the head office"): uv run python tools/head_office.py  (S7: add --slow 1)
tests/test_s06.py                 Session 6 checkpoint: reads mywork/head_office_client.py (8 tests; -k step1 ... step5)
catchup/s06/step1.py ... step5.py Session 6 catch-up files: the whole file at the end of each step
starters/s06_raw_llm_call.py      Session 6: an LLM call made with plain HTTP, no SDK
tests/test_s06_practice.py        Session 6 practice: reads mywork/s06_practice.py (-k easy / medium / hard)
starters/s06_practice.py          Session 6 practice starter: copy to mywork/s06_practice.py
tests/test_s07.py                 Session 7 checkpoint: reads mywork/async_branch.py (8 tests; -k step1 ... step5)
catchup/s07/step1.py ... step5.py Session 7 catch-up files: the whole file at the end of each step
starters/s07_llm_together.py      Session 7: three LLM questions, one by one and then together
tests/test_s07_practice.py        Session 7 practice: reads mywork/s07_practice.py (-k easy / medium / hard)
starters/s07_practice.py          Session 7 practice starter: copy to mywork/s07_practice.py
tests/test_s08.py                 Session 8 checkpoint: reads mywork/branch_api.py (9 tests; -k step1 ... step5)
catchup/s08/step1.py ... step5.py Session 8 catch-up files: the whole file at the end of each step
tests/test_s08_practice.py        Session 8 practice: reads mywork/s08_practice.py (-k easy / medium / hard)
starters/s08_practice.py          Session 8 practice starter: copy to mywork/s08_practice.py
starters/s08_starlette_demo.py    Session 8 demo: the same small server with Starlette only (run it, do not type it)
tests/test_s13.py                 Session 13 checkpoint: reads mywork/branch_api.py (9 tests; -k step1 ... step5; pretend LLM)
catchup/s13/step0.py ... step5.py Session 13 catch-up files (step0 = the finished Session 8 file)
starters/s13_repair_demo.py       Session 13 demo: shows the repair in your own file with a pretend LLM
tests/test_s13_practice.py        Session 13 practice: reads mywork/s13_practice.py (-k easy / medium / hard)
starters/s13_practice.py          Session 13 practice starter: copy to mywork/s13_practice.py
tests/test_s14.py                 Session 14 checkpoint: reads mywork/branch_api.py, check_prompt.py and prompts/ (9 tests)
catchup/s14/step1 ... step5       Session 14 catch-up folders: every file at the end of each step
starters/s14_cases.csv            Session 14: eight labelled complaints; copy to mywork/s14_cases.csv
labs/s08b_agent_preview/          Session 8b: CrewAI lab with its own pyproject.toml, tests, catch-up files and peek_inside.py; copy to mywork/agent_preview
tests/test_s09a.py                checks the Session 9a notebook (offline, 6 tests)
tests/test_s09b.py                Session 9b checkpoint (5 tests)
module01/s09a_first_call.ipynb    Session 9a notebook: hello.py rebuilt cell by cell
module01/terms_s09a.md            every new term from Session 9a, and where it comes back
module01/s09b_tokens.ipynb        Session 9b notebook: tokens, usage, cost, context window, embeddings
module01/tokens_utils.py          Session 9b helpers (count_tokens, cost_inr, wrapper_size, nearest ...)
module01/embeddings_10words.json  cached nomic-embed-text vectors for the ten words (no Ollama needed)
module01/reading_tokens.md        Session 9b pre-read
module01/terms_s09b.md            every new term from Session 9b, and where it comes back
cheatsheet/python-for-agents.md   the six Python patterns agents use
guides/Environment_Setup_Guide.docx  step-by-step setup guide with every fix (Session 9a)
mywork/                           your own work repository (ignored by this one; pushed to your GitHub)
.env.example                      copy to .env
pyproject.toml + uv.lock          pinned dependencies (uv sync)
```
Modules are added as the course progresses (`module01/ … module14/`).
