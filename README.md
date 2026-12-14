# Course assistant for "Data Literacy for Managers"

A command-line assistant that answers learner questions using only the course guide, cites the section it used, and declines topics outside the guide.

## Quick start

1. Install Python 3.10 or newer.
2. Create the environment:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

3. Run without a model:

   ```powershell
   python assistant.py --offline "What is the pass mark?"
   ```

4. Run unit tests and the offline evaluation:

   ```powershell
   pytest -q
   python evaluate.py --offline
   ```

## Web interface

Start the responsive web application:

```powershell
python app.py
```

Open `http://localhost:5000`. The server binds to `0.0.0.0`, so it can be exposed through a LAN or container host.

Run as a container:

```powershell
docker build -t course-assistant .
docker run --rm -p 8000:8000 -e PORT=8000 course-assistant
```

Open `http://localhost:8000` for the container. For public internet access, deploy with Render:

[Deploy to Render](https://render.com/deploy?repo=https://github.com/theonecal/Intern-test-calebmedere)

The repository includes `render.yaml`, which creates a Docker web service and sets safe offline mode by default.

The web interface includes:

- A chat view with optional AI mode
- A 14-day access deadline check
- A certificate progress check
- Keyboard submission and accessible live status text

## Gemini CLI or local model

For Gemini CLI, copy `.env.example` to `.env` and set:

- `LLM_PROVIDER=gemini-cli`
- `GEMINI_API_KEY`: your Gemini credential, kept locally and never committed.
- `LLM_MODEL=gemini-cli`

The assistant invokes the official Gemini CLI package through `npx` and keeps the existing JSON, citation, number, and fallback validation.

For the locally installed Ollama fallback:

```text
LLM_PROVIDER=ollama
LLM_API_KEY=not-needed
LLM_BASE_URL=http://localhost:11434/v1
LLM_MODEL=qwen2.5:0.5b
```

Without a model or with a failed model call, the assistant falls back to keyword matching over the guide.

## Bonus: access deadline

```powershell
python assistant.py --enrolled 2026-10-05 "Can I get more time?"
python assistant.py --enrolled 2026-10-05 --extension-used "Can I get more time?"
```

Dates are calculated by code, never by the model.

## Bonus: certificate progress summary

```powershell
python assistant.py --quizzes-passed 4 "How do I become eligible for a certificate?"
python assistant.py --quizzes-passed 6 --project-passed "When will my certificate arrive?"
```

This second learner support feature uses only the supplied quiz count and project status. It reports the remaining certificate requirements and never estimates grades or invents learner data.

## How it works

Question -> known-out-of-scope guard -> language model grounded by the whole guide -> JSON and section validator -> offline guide fallback.

The guide is short enough that vector search would add complexity without improving reliability.

## Evaluation

The fixed question set has 22 cases, including 8 known refusals. Current evidence: 33 tests pass, including web endpoint coverage, and the offline evaluation scores 22/22, with zero wrong answers. Run `python evaluate.py --offline` and `python evaluate.py` for model mode. The report is written to `eval_results.txt`.

## Limitations

- This is a command-line prototype, not a public web service.
- Retrieval is keyword-based and mainly suited to the six short guide sections.
- The live provider must expose a working chat-completions or compatible endpoint.
- A 22-question test set is not enough evidence for a real learner launch.
