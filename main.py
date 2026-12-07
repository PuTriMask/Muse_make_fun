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
  no compact-mapping pass. Literal -> node mapping is plain arithmetic
  (2*a-2 for a>0, -2*a-1 for a<0), no abs() call.
- Iterative Tarjan where each DFS frame holds a live iterator over the
  node's adjacency list; the `for w in it: ... break` pattern resumes
  the iterator, so there is no per-frame index bookkeeping at all.
- SCC pop checks x/!x without allocating a members list: when popping w,
  its negation is in the same SCC iff already popped into this component
  or still on the stack at/below the root's index. Singleton SCCs (stack
  top is the root) skip the check entirely, and nodes with no outgoing
  edges are marked done without pushing a frame.
- Early UNSAT exit: as soon as an SCC contains both x and !x,
  stop traversing that instance.
"""
import sys


def solve() -> None:
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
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
        g = graph
        d = data
        for _ in range(m):
            a = d[pos]
            b = d[pos + 1]
            pos += 2
            if a == -b:
                continue
            an = (a << 1) - 2 if a > 0 else (-a << 1) - 1
            bn = (b << 1) - 2 if b > 0 else (-b << 1) - 1
            g[an ^ 1].append(bn)
            g[bn ^ 1].append(an)

        index = [-1] * v2
        low = [0] * v2
        onstack = bytearray(v2)
        comp = [-1] * v2
        idx = index
        lo = low
        onst = onstack
        cm = comp
        st = []
        idx_counter = 0
        comp_id = 0
        unsat = False

        for root in range(v2):
            if idx[root] != -1:
                continue
            if not g[root]:
                idx[root] = lo[root] = idx_counter
                idx_counter += 1
                cm[root] = comp_id
                comp_id += 1
                continue
            vs = [[root, iter(g[root])]]
            idx[root] = lo[root] = idx_counter
            idx_counter += 1
            st.append(root)
            onst[root] = 1
            while vs:
                v, it = vs[-1]
                advanced = False
                for w in it:
                    iw = idx[w]
                    if iw == -1:
                        idx[w] = lo[w] = idx_counter
                        idx_counter += 1
                        st.append(w)
                        onst[w] = 1
                        vs.append([w, iter(g[w])])
                        advanced = True
                        break
                    elif onst[w] and iw < lo[v]:
                        lo[v] = iw
                if not advanced:
                    vs.pop()
                    if vs:
                        parent = vs[-1][0]
                        lv = lo[v]
                        if lv < lo[parent]:
                            lo[parent] = lv
                    if lo[v] == idx[v]:
                        if st[-1] == v:
                            w = st.pop()
                            onst[w] = 0
                            cm[w] = comp_id
                        else:
                            iv = idx[v]
                            while True:
                                w = st.pop()
                                onst[w] = 0
                                cm[w] = comp_id
                                nw = w ^ 1
                                if cm[nw] == comp_id or (onst[nw] and idx[nw] >= iv):
                                    unsat = True
                                if w == v:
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
