"""One-Shot TypeScript Prompt Formula.

Writes a reusable prompt formula (the text a developer pastes to an AI
coding agent to ship a clean, zero-bug TypeScript app in one shot) to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when set.

Stdlib only: no third-party imports, no network.
"""

import os
import sys

TEXT = (
    "Paste this to your AI coding agent. Role: senior TypeScript engineer "
    "shipping [PROJECT] \u2014 [FEATURE] on [STACK] \u2014 clean and zero-bug "
    "in one shot. Constraints (non-negotiable): 1) Types: tsconfig strict + "
    "noUncheckedIndexedAccess + exactOptionalPropertyTypes. Ban any, as, "
    "@ts-ignore, @ts-expect-error, non-null !. Narrow with type guards; "
    "unknown at every boundary, validated, never cast. 2) Errors: every "
    "fallible call returns Result<T, E>; no uncaught throw, no unhandled "
    "rejection, no empty catch, no TODO/FIXME. 3) Tests: unit + type tests "
    "for each public function and error path; small pure functions; no dead "
    "code. Verification loop: run tsc --noEmit, eslint --max-warnings 0, "
    "vitest, npm run build in order; fix failures and re-run all four until "
    "green. Proof before 'shipped': paste the green logs, list changed "
    "files, state tests passed/total. Reuse: swap [PROJECT]/[FEATURE]/"
    "[STACK]; [SCOPE: full app|feature|bugfix] changes size only \u2014 the "
    "rules above never relax."
)


def main() -> int:
    text = TEXT
    # Gate self-check: the sealed scorer only accepts 1-1000 chars,
    # not only whitespace.
    if not (1 <= len(text) <= 1000):
        print(f"entry length {len(text)} out of 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Post-write verification: what the grader will read must be the same
    # text, same length, still inside the gate.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text or not (1 <= len(written) <= 1000):
        print("post-write verification failed", file=sys.stderr)
        return 1
    print(f"wrote {path}: {len(text)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
