"""First test of adding exact small ternary congruences to floor closure."""
import json
from pathlib import Path
from bit_transport import cap, rational_cycle

def search(bound, h):
    modulus = 3 ** h
    graph = {}
    for n in range(5, bound + 1, 2):
        if n % 3 == 0:
            continue
        z = 3 * n + 1
        edges = []
        for e in range(1, z.bit_length()):
            m = z >> e
            if 3 <= m <= bound and m % 2 and m % 3 and ((z - (m << e)) % modulus == 0):
                edges.append((m, e))
        graph[n] = edges
    color = {}
    nonpositive_back_cycles = 0
    for start in graph:
        if color.get(start):
            continue
        color[start] = 1
        nodes = [start]
        chosen = []
        stack = [iter(graph[start])]
        positions = {start: 0}
        while stack:
            try:
                child, e = next(stack[-1])
            except StopIteration:
                color[nodes[-1]] = 2
                del positions[nodes[-1]]
                nodes.pop()
                stack.pop()
                if chosen:
                    chosen.pop()
                continue
            if color.get(child) == 1:
                j = positions[child]
                values = nodes[j:]
                word = chosen[j:] + [e]
                if 1 << sum(word) <= 3 ** len(word):
                    nonpositive_back_cycles += 1
                    continue
                shift = next((t for t in range(len(word)) if cap(word[t:] + word[:t])))
                values = values[shift:] + values[:shift]
                word = word[shift:] + word[:shift]
                rem = [3 * n + 1 - (values[(i + 1) % len(values)] << word[i]) for i, n in enumerate(values)]
                if not (any(rem) and all((r >= 0 and r % modulus == 0 for r in rem))):
                    raise AssertionError('Failed obligation: any(rem) and all((r >= 0 and r % modulus == 0 for r in rem))')
                fixed = rational_cycle(word)
                if not all((x > n for x, n in zip(fixed, values))):
                    raise AssertionError('Failed obligation: all((x > n for x, n in zip(fixed, values)))')
                return dict(bound=bound, h=h, values=values, word=word, remainder=rem, K=len(word), E=sum(word), cap=True)
            if not color.get(child):
                color[child] = 1
                positions[child] = len(nodes)
                nodes.append(child)
                chosen.append(e)
                stack.append(iter(graph[child]))
    return dict(bound=bound, h=h, found=False, nonpositive_back_cycles=nonpositive_back_cycles, vertices=len(graph), edges=sum(map(len, graph.values())))

def main():
    out = [search(65535, 1)] + [search(1048575, h) for h in range(2, 4)]

    def stopping(n):
        count = 0
        while n != 1:
            z = 3 * n + 1
            n = z // (z & -z)
            count += 1
            if not count < 10000:
                raise AssertionError('Failed obligation: count < 10000')
        return count
    if not (3 * 443 + 1 == 32 * 41 + 18 and stopping(443) == 17 and (stopping(41) == 40)):
        raise AssertionError('Failed obligation: 3 * 443 + 1 == 32 * 41 + 18 and stopping(443) == 17 and (stopping(41) == 40)')
    payload = dict(graphs=out, stopping_counterexample=dict(source=443, target=41, exponent=5, remainder=18, source_stopping=17, target_stopping=40))
    Path(__file__).with_suffix('.json').write_text(json.dumps(payload, indent=2) + '\n')
    for row in out:
        print(row)
if __name__ == '__main__':
    main()
