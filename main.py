#!/usr/bin/env python3
"""
The 64-Instance 2-SAT Sprint — make.fun
main.py (Python 3.13)

Input (stdin):
  T
  For each instance:
    N M
    M lines: a b  (literal a OR literal b)

Output: one line per instance: SAT / UNSAT

Method: implication graph + iterative Tarjan SCC, single pass.
Node: var v (0-based) -> 2*v for +v, 2*v+1 for -v. neg = node ^ 1.
Clause (a OR b) <=> (!a -> b) and (!b -> a)

Speed notes (ranking is by CPU time, 0.75s wall cap per hidden test):
- Single fast parse: map(int, read().split())
- Graph built directly while parsing — no second pass over clauses,
  no compact-mapping pass.
- Iterative Tarjan, parallel int stacks, locals bound in hot loop.
- Early UNSAT exit: as soon as an SCC contains both x and !x,
  stop traversing that instance.
"""
import sys


def solve() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    pos = 0
    t = data[0]
    pos = 1
    out = []
    append_out = out.append

    for _ in range(t):
        n = data[pos]
        m = data[pos + 1]
        pos += 2
        v2 = n << 1
        graph = [[] for _ in range(v2)]

        # Build implication graph directly from the token stream.
        for _ in range(m):
            a = data[pos]
            b = data[pos + 1]
            pos += 2
            if a == -b:
                continue
            # node(a)
            av = a - 1 if a > 0 else -a - 1
            bv = b - 1 if b > 0 else -b - 1
            a_node = (av << 1) | (0 if a > 0 else 1)
            b_node = (bv << 1) | (0 if b > 0 else 1)
            graph[a_node ^ 1].append(b_node)
            graph[b_node ^ 1].append(a_node)

        # Iterative Tarjan
        index = [-1] * v2
        low = [0] * v2
        onstack = bytearray(v2)
        comp = [-1] * v2
        stack = []
        idx_counter = 0
        comp_id = 0
        unsat = False

        g = graph
        idx = index
        lo = low
        onst = onstack
        cm = comp
        st = stack

        for root in range(v2):
            if unsat or idx[root] != -1:
                continue
            vs = [root]
            iters = [0]
            idx[root] = lo[root] = idx_counter
            idx_counter += 1
            st.append(root)
            onst[root] = 1
            while vs:
                v = vs[-1]
                i = iters[-1]
                gv = g[v]
                if i < len(gv):
                    iters[-1] = i + 1
                    w = gv[i]
                    iw = idx[w]
                    if iw == -1:
                        idx[w] = lo[w] = idx_counter
                        idx_counter += 1
                        st.append(w)
                        onst[w] = 1
                        vs.append(w)
                        iters.append(0)
                    elif onst[w] and iw < lo[v]:
                        lo[v] = iw
                else:
                    vs.pop()
                    iters.pop()
                    if vs:
                        parent = vs[-1]
                        lv = lo[v]
                        if lv < lo[parent]:
                            lo[parent] = lv
                    if lo[v] == idx[v]:
                        # pop SCC, collect members for x / !x check
                        members = []
                        while True:
                            w = st.pop()
                            onst[w] = 0
                            cm[w] = comp_id
                            members.append(w)
                            if w == v:
                                break
                        # if any member's negation is in this SCC -> UNSAT
                        for w in members:
                            if cm[w ^ 1] == comp_id:
                                unsat = True
                                break
                        comp_id += 1
                        if unsat:
                            break
            if unsat:
                break

        append_out("UNSAT" if unsat else "SAT")

    sys.stdout.write("\n".join(out))
    if out:
        sys.stdout.write("\n")


if __name__ == "__main__":
    solve()
