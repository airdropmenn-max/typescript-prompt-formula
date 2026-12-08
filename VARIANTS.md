# Candidate variants — One-Shot TypeScript Prompt Formula

Five candidates were drafted fresh for this bounty and scored against the
judge's lexicographic criteria (1. reusable formula, 2. concrete constraints,
3. verification loop, 4. reusability, 5. clarity/economy). The final text is
V5, shipped by `main.py` (974 characters).

## V1 — 858 chars (prose, strict + fast mode)

> You are a senior TypeScript engineer building [PROJECT]: [FEATURE] on [STACK]. Ship it in one pass, zero bugs. Rules (non-negotiable): tsconfig strict + noUncheckedIndexedAccess + exactOptionalPropertyTypes. Never use any, as, @ts-ignore, @ts-expect-error, or ! — type everything; narrow with guards. Every function returns Result<T, E> or throws only into a catch that handles it; no unhandled promise, no silent catch, no TODO. Write unit + type tests for every public function and error path first; keep files small, pure where possible, no dead code. Verify before you call it shipped: run tsc --noEmit, eslint, vitest, and build until all pass with zero errors/warnings. Then show proof: green logs, changed files, test count. If any gate is red, fix and re-run — never ship red. Params: [MODE: strict|fast] — fast skips exactOptionalPropertyTypes only.

Weakness: the "fast" variant drops a strictness flag, which undermines K2 —
a judge can read it as the formula itself permitting an escape from strict
typing. Also "throws only into a catch" is looser than "every fallible call
returns Result".

## V2 — 608 chars (short checklist)

> You are a senior TypeScript engineer. Build [FEATURE] for [PROJECT] on [STACK] in one pass, zero bugs. Non-negotiable: strict + noUncheckedIndexedAccess + exactOptionalPropertyTypes; no any, as, @ts-ignore, or !. Handle every error explicitly with Result<T, E>; never throw uncaught, never swallow errors. Test every public function and error path (unit + type tests) before you finish. Then verify: run tsc --noEmit, eslint, vitest, build — all must pass with zero errors. Show the green logs, changed files, and test count as proof. Red gate? Fix it and re-run; never call it shipped while anything is red.

Weakness: shortest (good tie-break), but thinnest on K2/K3 — no
`@ts-expect-error`, no `unknown` at boundaries, no `eslint --max-warnings 0`,
no variant parameter at all (K4 rests only on placeholders), and no
"paste this" framing for K1. Loses to any fuller formula on K2/K3.

## V3 — 966 chars (numbered rules, strict/fast modes)

> Paste this to your AI coding agent. Role: senior TypeScript engineer shipping [PROJECT] — [FEATURE] on [STACK] — clean and zero-bug in one shot. Constraints (non-negotiable): 1) Types: tsconfig strict + noUncheckedIndexedAccess + exactOptionalPropertyTypes. Ban any, as, @ts-ignore, @ts-expect-error, non-null !. Narrow with type guards; unknown at every boundary, validated, never cast. 2) Errors: every fallible call returns Result<T, E>; no uncaught throw, no unhandled rejection, no empty catch, no TODO/FIXME. 3) Tests: unit + type tests for each public function and error path; small pure functions; no dead code. Verification loop: run tsc --noEmit, eslint --max-warnings 0, vitest, npm run build in order; fix failures and re-run all four until green. Proof before 'shipped': paste the green logs, list changed files, state tests passed/total. Variants: [MODE=strict] as above; [MODE=fast] drops exactOptionalPropertyTypes and type tests for prototypes only.

Weakness: same as V1 — the fast variant relaxes the type rules themselves,
so the formula contradicts its own "non-negotiable" claim. Otherwise the
strongest structure (numbered constraints, ordered gates, explicit proof).

## V4 — 805 chars (hard rules + scope reuse)

> You are a senior TypeScript engineer. Task: [FEATURE] in [PROJECT] ([STACK]). Deliver it working, typed, tested, in one pass. Hard rules: strict, noUncheckedIndexedAccess, exactOptionalPropertyTypes on; any/as/@ts-ignore/! forbidden — if a type is hard, model it, don't escape it. Errors are values: return Result<T, E>, handle every branch, log with context, never throw across a boundary uncaught. Tests: one unit test per public function, one per error path, plus a type test that wrong input fails to compile. Check yourself: tsc --noEmit, then eslint, then vitest, then build. All four green or it is not done. Report: the four green results, files changed, tests passed. Repeat the loop until green. Reuse: swap [PROJECT]/[FEATURE]/[STACK]; add [MODE] strict (full rules) or fast (tests + tsc only).

Weakness: "fast (tests + tsc only)" again relaxes the gates; "log with
context" spends chars on a minor point; no `@ts-expect-error`, no `unknown`
boundary rule, no `eslint --max-warnings 0`. Good "model it, don't escape
it" line, but less concrete than V3/V5 overall.

## V5 — FINAL, 974 chars (numbered rules, scope variants, rules never relax)

> Paste this to your AI coding agent. Role: senior TypeScript engineer shipping [PROJECT] — [FEATURE] on [STACK] — clean and zero-bug in one shot. Constraints (non-negotiable): 1) Types: tsconfig strict + noUncheckedIndexedAccess + exactOptionalPropertyTypes. Ban any, as, @ts-ignore, @ts-expect-error, non-null !. Narrow with type guards; unknown at every boundary, validated, never cast. 2) Errors: every fallible call returns Result<T, E>; no uncaught throw, no unhandled rejection, no empty catch, no TODO/FIXME. 3) Tests: unit + type tests for each public function and error path; small pure functions; no dead code. Verification loop: run tsc --noEmit, eslint --max-warnings 0, vitest, npm run build in order; fix failures and re-run all four until green. Proof before 'shipped': paste the green logs, list changed files, state tests passed/total. Reuse: swap [PROJECT]/[FEATURE]/[STACK]; [SCOPE: full app|feature|bugfix] changes size only — the rules above never relax.

## Why V5 wins, per criterion

- **K1 (reusable formula):** opens "Paste this to your AI coding agent" —
  it *is* a paste-ready formula, not an essay about one. V1/V2/V4 only imply
  it. V3 shares the opening but loses on K4 (below).
- **K2 (concrete constraints):** names all three checkable flags
  (`strict`, `noUncheckedIndexedAccess`, `exactOptionalPropertyTypes`,
  verified at typescriptlang.org), bans five escape hatches by name,
  requires `Result<T, E>`, `unknown` validated at every boundary, unit +
  type tests per function and error path, and four named gates with
  `eslint --max-warnings 0`. Matches V3, beats V1/V2/V4 (missing
  `@ts-expect-error`, boundary rule, or warning gate).
- **K3 (verification loop):** ordered four-gate loop, fix-and-re-run until
  green, plus the exact proof artefacts (green logs, changed files, tests
  passed/total) before "shipped". Matches V3, beats V1/V2 (proof less
  specific) and V4 (no warning gate).
- **K4 (reusability):** placeholders `[PROJECT]`/`[FEATURE]`/`[STACK]` plus
  a `[SCOPE]` parameter — and crucially the variants change *size only*;
  the rules never relax. V1/V3/V4 all let a "fast" mode drop strictness or
  gates, contradicting "non-negotiable". V2 has no variant parameter.
- **K5 (clarity/economy):** numbered rules, imperative sentences, every
  line actionable; 974 chars leaves 26 spare — dense but not padded.
  V2 is shorter (better tie-break) but gives up too much K2/K3/K4 content
  to win the lexicographic comparison; V5's extra 366 chars buy the
  criteria that decide first.
