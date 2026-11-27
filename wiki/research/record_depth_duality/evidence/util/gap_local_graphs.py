"""Test whether a bounded local mechanical language admits native G cycles."""
from __future__ import annotations

from collections import deque

from .gap_cocycle import gap, trace
from .guarded_cf import factors
from .native import require


def test(m, k):
    histories = [w for _, _, w in factors(3, k - 1)]
    hist_index = {w: i for i, w in enumerate(histories)}
    words = {w for _, _, w in factors(3, k)}
    transitions = [[] for _ in histories]
    for w, h in hist_index.items():
        for e in (1, 2):
            if w + (e,) in words:
                transitions[h].append((e, hist_index[w[1:] + (e,)]))
    nh = len(histories)
    size = (m - 3) * nh
    adjacency = [[] for _ in range(size)]
    reverse = [[] for _ in range(size)]

    def node(d, h):
        return (d - 4) * nh + h

    for d in range(4, m + 1):
        for h in range(nh):
            u = node(d, h)
            for e, next_h in transitions[h]:
                z = gap(d, e)
                if z is not None and 4 <= z <= m:
                    v = node(z, next_h)
                    adjacency[u].append((e, v))
                    reverse[v].append(u)
    degree = [len(row) for row in adjacency]
    dead = [n == 0 for n in degree]
    longest = [0] * size
    choices = [None] * size
    queue = deque((u for u in range(size) if dead[u]))
    while queue:
        v = queue.popleft()
        for u in reverse[v]:
            if dead[u]:
                continue
            if longest[v] + 1 > longest[u]:
                longest[u] = longest[v] + 1
                choices[u] = v
            degree[u] -= 1
            if degree[u] == 0:
                dead[u] = True
                queue.append(u)
    live = [u for u in range(size) if not dead[u]]
    out = {
        'cap': m,
        'local_window': k,
        'graph_states': size,
        'states_with_infinite_SFT_path': len(live),
    }
    if live:
        u, seen, path, labels = (live[0], {}, [], [])
        while u not in seen:
            seen[u] = len(path)
            path.append(u)
            e, v = next(((e, v) for e, v in adjacency[u] if not dead[v]))
            labels.append(e)
            u = v
        word = tuple(labels[seen[u] :])
        states = [v // nh + 4 for v in path[seen[u] :]] + [u // nh + 4]
        direct_states, ok = trace(states[0], word)
        require(ok and direct_states == states, 'ok and direct_states == states')
        require(
            all(
                (
                    tuple((word * ((k + len(word) - 1) // len(word) + 1))[i : i + k])
                    in words
                    for i in range(len(word))
                )
            ),
            'all((tuple((word * ((k + len(word) - 1) // len(word) + 1))[i:i + k]) in words for i in range(len(word))))',
        )
        mechanical = word in {w for _, _, w in factors(3, len(word))}
        out['cycle'] = {
            'word': word,
            'states': states,
            'itself_a_critical_factor': mechanical,
        }
    else:
        require(
            all(
                (
                    longest[u] >= longest[v] + 1
                    for u in range(size)
                    for _, v in adjacency[u]
                )
            ),
            'all((longest[u] >= longest[v] + 1 for u in range(size) for _, v in adjacency[u]))',
        )
        u = max(range(size), key=lambda u: longest[u])
        out['maximum_confined_steps_above_three'] = longest[u]
        path, labels = ([u // nh + 4], [])
        while choices[u] is not None:
            v = choices[u]
            e = next((e for e, z in adjacency[u] if z == v))
            labels.append(e)
            path.append(v // nh + 4)
            u = v
        out['longest_witness'] = {'states': path, 'word': labels}
    return out


def run():
    results = [test(2048, k) for k in (2, 3, 5, 7, 8, 12, 16)]
    require(
        all((not row['states_with_infinite_SFT_path'] for row in results)),
        "all((not row['states_with_infinite_SFT_path'] for row in results))",
    )
    rows = [test(m, 2) for m in (64, 256, 1024, 4096, 16384, 65536)]
    require(
        all((not row['states_with_infinite_SFT_path'] for row in rows)),
        "all((not row['states_with_infinite_SFT_path'] for row in rows))",
    )
    require(
        [row['maximum_confined_steps_above_three'] for row in rows]
        == [27, 39, 73, 128, 140, 174],
        "[row['maximum_confined_steps_above_three'] for row in rows] == [27, 39, 73, 128, 140, 174]",
    )
    return {'local_languages': results, 'no_aa': rows}
