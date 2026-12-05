# Build instructions — Viral AI One-Line Jokes

## Task and judge
Write exactly one original, funny joke (1–280 characters) that an AI can tell in one line. The judge prioritizes: (1) genuine laugh / strong punchline, (2) originality rather than a stock AI joke, (3) clear setup and payoff in one line, (4) concise wording and easy comprehension, (5) distinctive AI-related angle without generic hallucination or token jokes.

## Avoid repetition
Do not reuse motifs already used in other entries: context windows, missed deadlines, green CI checks/production bridge, database deletion/replicas, calendar sabotage, or emoji/market jokes. Explore fresh everyday situations (first date, book club, family group chat, customer support, restaurant, school) with an AI-specific twist. Avoid famous stock jokes and obvious recursion/CAPTCHA/"works on my machine" lines.

## Constraints
- Python 3.13 standard library only; root `main.py`.
- Write one UTF-8 line to `/output/entry.txt`, 1–280 characters, exactly one trailing newline, no leading/trailing spaces, no blank lines, no stdout/stderr, no network, no randomness, no external dependencies.
- Include MIT LICENSE, STRATEGY.md with at least 15 candidates and scored comparison, and README.md from `readme-template.json` with exactly 3 official make.fun badge URLs, bounty link, referral `jknr710v`, run command `python3.13 main.py`.
- No extra output files.

## Verification
- Python 3.13.18: `/home/aleksandar/makefun-vibration-20261201/tools/python313/runtime/python/bin/python3.13`.
- Run py_compile and two clean independent runs; compare exact bytes/SHA256; verify UTF-8, one visible line <=280 chars, nonblank, exactly one output file, no stdout/stderr, no network imports.
- Do not commit, push or submit; orchestrator verifies independently.
