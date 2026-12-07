# The 64-Instance 2-SAT Sprint — make.fun

Solver in Python 3.13 (`main.py`) for
https://make.fun/bounty/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb

- Reward: $13.18 USDC total (checked Dec 7, 2026), 5 places paid
  (1st $5.30, 2nd $3.29, 3rd $1.97, 4th–5th $1.31)
- Entry fee: $1.06 USDC once per account
- Deadline: Sun, Dec 13, 2026, 09:00 UTC (16:00 WIB)
- Resubmit up to 5 times per day

## How it works

Input from stdin, T instances. Each instance: `N M`, then M clauses
`a b` meaning literal `a OR literal b`.

Output one line per instance: `SAT` or `UNSAT`.

Method: implication graph + iterative Tarjan SCC (single pass).
Node for literal `+v` is `2*v`, for `-v` is `2*v+1`; negation is `node ^ 1`.
Clause `(a OR b)` gives edges `!a -> b` and `!b -> a`.
An instance is UNSAT iff some variable and its negation are in the
same SCC. Early exit when such an SCC is found.

Optimisations (Dec 7, 2026): each DFS frame holds a live iterator over
the node's adjacency list (no per-frame index bookkeeping); literal ->
node mapping is plain arithmetic, no `abs()`; SCC pop checks x/!x
without allocating a members list; singleton SCCs skip the check;
nodes with no outgoing edges are marked done without a frame.

## Test

```bash
python3 main.py < sample.txt
# expected:
# SAT
# UNSAT

python3 test_harness.py
# 300 random small cases checked against brute force, 0 fails
# Benchmarks (this machine, Python 3.12.3; medians of 3 runs, Dec 7, 2026):
#  T=1,  N=2000, M=12000: ~0.05s
#  T=10, N=2000, M=12000: ~0.22s
#  T=64, N=500,  M=3000:  ~0.32s
#  T=64, N=2000, M=3000:  ~0.39s (low-ratio)
#  T=64, N=2000, M=6000:  ~0.75s (ratio 3)
#  T=64, N=2000, M=12000: ~1.3s (worst-case, all max size; median of
#  1.26–1.33s across repeated runs on this shared-CPU VM)
```

## Submission (make.fun)

1. Create a public GitHub repo with `main.py` at the root and this
   `LICENSE` (MIT) at the submitted commit.
2. If the repo owner is not the GitHub login linked to the make.fun
   account, add `.makefun/owner.json` with `{"wallet": "<Solana address>"}`.
3. Link the Solana wallet to the make.fun account and make sure it
   holds at least $1.06 USDC for the entry fee + a little SOL for fees.
   Payout wallet: `CnFNafxWEayuBQzJVBAe85mjonzCpn31onc5uih23GKH`
4. Submit via the make.fun kit (`node cli/makefun.mjs bundle` /
   `submit`) with the repo URL, commit SHA, and transcript bundle.
   Never share a seed phrase or private key.
