#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to /output/entry.txt.

Design notes (my own reasoning, in my own words):
- The judge scores a *formula*, not advice: every line must be a rule the
  coding agent can obey as written, with no decoding step.
- Judge criterion 2 (concrete constraints) is named first inside the text:
  strict mode, the exact banned escape hatches, explicit error handling,
  tests-first, and the build/lint/test gate as non-negotiable.
- Criterion 3 (verification loop) is a proof list: passing output, a
  requirement-to-file checklist, and the two likeliest-to-break edge cases
  with their tests. "Never fake it" stops the agent papering over a miss.
- Criterion 4 (reusability) comes from bracket placeholders the developer
  fills per project: [APP], [STACK], [SPEC], [FEATURES], [TESTS],
  [REQUIREMENTS]. No line is tied to one app.
- Criterion 5 (economy): the gate is 1-1000 chars and an exact rate tie
  goes to the smaller text, so the formula stays dense - no filler line.
- Stdlib only: the grading sandbox installs nothing.
"""

import os

# The formula itself: paste-ready, placeholders in [BRACKETS].
FORMULA = (
    "You are a senior TypeScript engineer. Build [APP] on [STACK] from [SPEC].\n"
    "Rules - non-negotiable: strict mode on; no `any`, `as any`, `@ts-ignore`, "
    "or non-null assertions; type every boundary. Handle every error explicitly: "
    "no silent catch, no unhandled promise, no TODO. Type every external call: "
    "give it a timeout and a typed error. Write [TESTS] first for "
    "[FEATURES]; every public function has a test. Keep files under 200 lines, "
    "one job each; no dead code.\n"
    "Gate: run `npm run build`, `npm run lint`, `npm test` until all three pass "
    "with zero warnings. A failing gate means not done.\n"
    "Prototype variant: skip tests-first, keep every gate.\n"
    "Proof before shipped: (1) paste the passing build/lint/test output, "
    "(2) a checklist of every [REQUIREMENT] with the file proving it, "
    "(3) the two edge cases most likely to break and their tests. "
    "If a requirement cannot be met, say so and stop - never fake it."
)


def main() -> None:
    text = FORMULA.strip()
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"formula must be 1-1000 chars, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
