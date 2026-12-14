# 356 Bytes: LIS for 50 Cases of 50,000 Numbers in O(n log n)

[![Bounty](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![Rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/banggipalok-coder/tiny-lis-golf/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![Reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/banggipalok-coder/tiny-lis-golf/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

A 356-byte Python 3 solution for the make.fun bounty "Tiny LIS: Shortest
Python Subsequence Solver Wins". For each test case it prints the length of
the longest strictly increasing subsequence (LIS). The whole solver is the
single file `main.py` (356 bytes, standard library only, no network).

## Algorithm

Patience sorting in O(n log n) time and O(n) worst-case extra space per case:

- Maintain `t`, where `t[k]` is the smallest possible tail value of an
  increasing subsequence of length `k + 1` seen so far. `t` stays sorted.
- For each value `x`, binary-search the leftmost position `j` with
  `t[j] >= x` using `bisect_left` (leftmost placement is what makes the
  subsequence *strictly* increasing: equal values replace, never extend).
- Replace `t[j]` with `x`, or append `x` when `j == len(t)`. The golfed
  slice assignment `t[j:j+1] = x,` does both in one statement.
- The answer for the case is `len(t)`.

Parsing reads the whole input file once and converts every whitespace
separated token with `map(int, ...)` into one list of ints. A single index
walks that list: first `T`, then per case the count `N` followed by its `N`
values, so no per-case re-splitting is needed.

## Harness I/O

The grader runs `python3 -P -s /bot/main.py` once per case file with the
repository read-only at `/bot`, working directory `/`, one `<id>.in` file in
the input directory, and an empty writable output directory. `main.py`
therefore:

- takes the input directory from `MAKEFUN_INPUT_DIR` (fallback `/input`) and
  the output directory from `MAKEFUN_OUTPUT_DIR` (fallback `/output`),
- processes every `*.in` file found there,
- writes `<id>.out` (same stem) into the output directory with one answer per
  line, ending with a newline.

Input format: line 1 is `T` (1–50); each case is `N` (1–50,000) followed by
`N` signed 32-bit integers. Output: `T` lines, the LIS length per case.

## Verification

All checks below were run locally against the final 356-byte `main.py` with
the grader-style invocation `python3 -P -s main.py` and the
`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` environment variables pointing at
temporary test directories:

- Public sample: input `3 / 6 / 10 9 2 5 3 7 / 5 / 7 7 7 7 7 / 8 / 0 1 0 3 2 3 8 4`
  produces exactly `3`, `1`, `5`, each on its own line.
- Randomized differential testing against an independent O(n²) dynamic
  programming brute force: 1,350 cases (seed 12345) plus 750 cases
  (seed 777), 2,100 cases total, covering duplicates, negative values,
  strictly decreasing runs, constant arrays, `N = 1`, and wide-range values.
  Every output matched the brute force exactly.
- Edge cases: `[5]` → `1`, `[5, 4, 3, 2, 1]` → `1`, `[-2, -1, 0, 1]` → `4`,
  `[2, 2, 2]` → `1`.
- Multiple files: dotted stems (`a.b.in` → `a.b.out`) and non-`.in` files in
  the input directory are handled correctly.
- Performance: worst-case size `T = 50`, `N = 50,000` random signed 32-bit
  integers (seed 999, 2.5 million numbers) finished in 1.52 s best /
  1.98 s median / 2.53 s slowest over 5 runs on a shared-CPU VM, producing
  50 answer lines (first five: 437, 436, 441, 435, 442).

## Run locally

```bash
mkdir -p in out
printf '3\n6\n10 9 2 5 3 7\n5\n7 7 7 7 7\n8\n0 1 0 3 2 3 8 4\n' > in/sample.in
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/sample.out
# 3
# 1
# 5
```

## License

MIT — see `LICENSE`.
