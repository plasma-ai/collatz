"""Explore the entire reachable floor graph, with no cutoff on orbit height.

This does not infer acyclicity from convergence of the ordinary map. Each
nonliteral edge is followed too. A resource cap aborts instead of certifying.
"""
import json
from pathlib import Path
from bit_transport import cap, rational_cycle

def edges(n, modulus=9):
    z = 3 * n + 1
    return [(z >> e, e) for e in range(1, z.bit_length()) if z >> e >= 5 and (z >> e) % 2 and (z >> e) % 3 and ((z - (z >> e << e)) % modulus == 0)]

def search(bound, modulus=9, state_cap=5000000):
    color = {}
    edges_count = 0
    peak = 0
    max_depth = 0
    rank = {}
    for start in range(5, bound + 1, 2):
        if start % 3 == 0 or color.get(start):
            continue
        color[start] = 1
        nodes, chosen, positions = ([start], [], {start: 0})
        first = edges(start, modulus)
        stack = [iter(first)]
        best = [0]
        edges_count += len(first)
        while stack:
            if not len(color) <= state_cap:
                raise AssertionError('state cap, not a result')
            peak = max(peak, nodes[-1])
            max_depth = max(max_depth, len(stack))
            try:
                child, e = next(stack[-1])
            except StopIteration:
                node = nodes.pop()
                color[node] = 2
                rank[node] = best.pop()
                if best:
                    best[-1] = max(best[-1], rank[node] + 1)
                del positions[node]
                stack.pop()
                if chosen:
                    chosen.pop()
                continue
            if color.get(child) == 1:
                j = positions[child]
                values = nodes[j:]
                word = chosen[j:] + [e]
                D = (1 << sum(word)) - 3 ** len(word)
                rem = [3 * n + 1 - (values[(i + 1) % len(values)] << v) for i, (n, v) in enumerate(zip(values, word))]
                if not all((0 <= r < 1 << v and r % modulus == 0 for r, v in zip(rem, word))):
                    raise AssertionError('Failed obligation: all((0 <= r < 1 << v and r % modulus == 0 for r, v in zip(rem, word)))')
                shift = next((i for i in range(len(word)) if cap(word[i:] + word[:i])))
                return dict(bound=bound, modulus=modulus, cycle=True, D=str(D), values=values[shift:] + values[:shift], word=word[shift:] + word[:shift], remainders=rem[shift:] + rem[:shift])
            if color.get(child) == 2:
                best[-1] = max(best[-1], rank[child] + 1)
                continue
            color[child] = 1
            positions[child] = len(nodes)
            nodes.append(child)
            chosen.append(e)
            nxt = edges(child, modulus)
            edges_count += len(nxt)
            stack.append(iter(nxt))
            best.append(0)
    audited = 0
    for n in rank:
        for m, e in edges(n, modulus):
            if not (m in rank and rank[n] > rank[m]):
                raise AssertionError('Failed obligation: m in rank and rank[n] > rank[m]')
            audited += 1
    if not audited == edges_count:
        raise AssertionError('Failed obligation: audited == edges_count')
    return dict(bound=bound, modulus=modulus, cycle=False, vertices=len(rank), edges=edges_count, peak=peak, max_depth=max_depth, max_rank=max(rank.values()), rank_443=rank.get(443), rank_41=rank.get(41))
if __name__ == '__main__':
    import sys
    bound = int(sys.argv[1]) if len(sys.argv) > 1 else 1048575
    out = search(bound)
    print(json.dumps(out, indent=2))
    Path(__file__).with_suffix('.json').write_text(json.dumps(out, indent=2) + '\n')
