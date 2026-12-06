# The 64-Instance 2-SAT Sprint — make.fun

Solver in Python 3.13 (`main.py`) for
https://make.fun/bounty/u-bryanphan-the-64-instance-2-sat-sprint-7fea93bb

- Reward: $11.06 USDC total, 5 places paid
  (1st $4.45, 2nd $2.76, 3rd $1.65, 4th–5th $1.10)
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

## Test

```bash
python3 main.py < sample.txt
# expected:
# SAT
# UNSAT

python3 test_harness.py
# 300 random small cases checked against brute force, 0 fails
# Benchmarks (this machine, Python 3.12):
#  T=1,  N=2000, M=12000: ~0.05s
#  T=10, N=2000, M=12000: ~0.26s
#  T=64, N=500,  M=3000:  ~0.40s
#  T=64, N=2000, M=12000: ~1.7s (worst-case, all max size)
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
