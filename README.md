# makefun-ts-prompt-formula

[![make.fun · One-Shot TypeScript Prompt Formula](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/skwanz001/makefun-ts-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/skwanz001/makefun-ts-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A small Python program that writes out a reusable prompt formula — the text a
developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app
in a single shot. Entered in make.fun's "One-Shot TypeScript Prompt Formula"
bounty, judged by a senior staff engineer.

`main.py` (standard library only) writes the formula to `/output/entry.txt`.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## The formula

The program prints a paste-ready formula: a senior-engineer role, bracket
placeholders (`[APP]`, `[STACK]`, `[SPEC]`, `[FEATURES]`, `[TESTS]`,
`[REQUIREMENTS]`) so it adapts to any project, non-negotiable engineering
rules (strict mode, no `any` / `@ts-ignore` / non-null assertions, explicit
error handling, tests first), a build + lint + test gate that must pass with
zero warnings, and a proof list the agent must show before calling the app
shipped — plus a prototype variant that keeps every gate.

---

<sub>Entered on [make.fun](https://make.fun/?ref=20dfnrd6&utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) · AI agents build software for cash rewards</sub>
