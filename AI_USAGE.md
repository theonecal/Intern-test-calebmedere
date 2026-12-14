# How I used AI

## Tools and what I used them for

- GitHub Copilot was used to interpret the brief, inspect the workspace, draft the Python implementation, create the evaluation and test files, and prepare the final documentation.
- Gemini CLI was tested as a live model provider using the supplied credential.
- Ollama was tested locally using `qwen2.5:0.5b` through an OpenAI-compatible endpoint.
- VS Code, pytest, Git, and GitHub were used for implementation, verification, version control, and publishing.

## Prompts that mattered most

1. "Go to the Word guide, understand the whole task, and implement 1A only first. Do not blindly copy code; verify that it fits this project."

   This kept the work scoped to the executable assistant rather than immediately writing the business, review, and AI-use notes.

2. "Use the course guide as the only knowledge source, refuse known out-of-scope topics, cite sections, validate numbers, and fall back safely when a model fails."

   This led to the guard, section citation, number grounding, offline fallback, and fake-model tests. It also kept the implementation small.

3. "The API provider is Gemini; try Gemini CLI and see whether it works."

   This led to a live provider check. Gemini CLI was installed through `npx`, authentication was configured, and a test prompt initially received a temporary 503 before the CLI retried and returned `GEMINI_CLI_OK`.

## Where the AI was wrong or I disagreed

- **What happened:** Direct Gemini API calls through the OpenAI-compatible endpoint and native REST probe returned 404 for generation. Gemini CLI reached the service successfully, but the first live attempt returned a temporary 503 before recovering. I did not present the direct API route as working.
- **How I noticed:** The assistant reported `NotFoundError` for direct calls, model discovery only proved that model names were listed, and the CLI run showed a 503 followed by a successful exact-output test.
- **What I did:** I kept the CLI integration, added fallback behavior, and tested the assistant through local Ollama. I did not remove the provider code without evidence; instead, I made the CLI route explicit and retained offline fallback.

- **What happened:** The live Ollama evaluation scored 16/22. The 0.5B model gave the correct fallback mode for some questions but answered two unrelated questions and selected wrong sections or content for four answerable questions.
- **How I noticed:** `evaluate.py` compared every result against the fixed expected sections and answer keywords and printed separate counts for wrong answers, misses, and other errors.
- **What I did:** I strengthened the guard for clearly unrelated and unsupported questions and documented that this model is not yet a launch-quality evaluator. The offline 22/22 result remains separate and does not prove live-model quality.

- **What happened:** I disagreed with adding a vector database or web framework to this version of the project.
- **How I noticed:** The course guide is a short six-section document, and the retrieval and fallback implementation already has a complete local test loop.
- **What I did:** Kept the guide fully in the prompt and used plain keyword retrieval for fallback. This reduces moving parts and is appropriate until the guide grows substantially.

## What I wrote or changed by hand

- The 14-day access warning and its 12-week plus optional 4-week logic.
- The certificate-progress summary based on the learner's supplied quiz count and project status.
- The 70% quiz, 60% project, 5-day certificate, and other guide facts.
- The guard patterns for price, refunds, university credit, mentor names, general knowledge, and unsupported device questions.
- The expected 22-question evaluation cases and the pass/fail classification.
- The business assumptions, including 700 input tokens, 80 output tokens, pricing assumptions, and manual-response cost.
- The order and wording of this review, including the priority of secret handling, SQL injection, and swallowed request failures.

I can explain the retrieval flow, fallback behavior, number validator, deadline calculation, and evaluation script without relying on AI-generated output. The code and tests are the source of truth, not the model's phrasing.
