# Engineering Rules (Phase 1)

These rules apply to all implementation work for HAIOSA unless explicitly overridden.

## 1) No emojis

- Do not use emojis in code, logs, comments, docs, commit messages, or CLI output.

## 2) Modular structure

- Build with modular architecture.
- Keep concerns separated by responsibility (ingestion, transformation, state, policy, guardrails, evaluation, utilities).
- Avoid monolithic files and tightly coupled modules.

## 3) Professional Python naming

- Use professional, descriptive, snake_case file names for Python modules.
- Avoid ambiguous or temporary file names such as `test1.py`, `new.py`, or `final.py`.

## 4) Professional `src/` structure

- Keep `src/` clean and production-oriented.
- Use clear package boundaries and consistent naming across directories and files.
- Keep layout maintainable and scalable as the codebase grows.

## 5) Comments discipline + file header summary

- Do not add comments everywhere.
- Add comments only where human intervention or non-obvious logic needs explanation.
- Add a short summary header at the top of every Python file describing purpose and role.

## 6) Avoid `try/except` unless required

- Do not add `try/except` blocks by default.
- Use exceptions only when required for explicit error handling, controlled recovery, or debugging needs.
- Prefer failing fast with clear errors over broad exception swallowing.

## 7) Professional terminal logs

- Logs must be clean, professional, and high signal.
- Log important process checkpoints and outcomes.
- Logs should clearly communicate:
  - current step and process status
  - what is running now
  - what failed (if anything)
  - data progress indicators (counts, processed units, completion state)
  - what is complete vs pending
- Avoid noisy, redundant, or low-value log spam.

## 8) Ask for clarity when needed

- Ask clarifying questions whenever additional detail from the user can improve correctness, architecture, or decision quality.
- Ask for user preferences when implementation choices have meaningful tradeoffs.
- Use concise, direct questions tied to concrete decisions.

## 9) Optimize for efficiency

- Prefer the most efficient and scalable system design and implementation approach by default.
- Avoid unnecessary sequential execution when safe parallel execution is possible.
- Optimize data read/write paths, batching, and transformations for performance and reliability.
- Keep complexity justified: use simple solutions when they are both correct and efficient.
