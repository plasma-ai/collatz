"""Joint survival, long-chain counterexamples and component accounting."""
from collections import Counter
from .exact import check, path
from .transport import window_cell, window_paths, transport_cell, step


def cell(n, k, multiplier=3, forcing=1):
    return window_cell(n, k, multiplier, forcing)


def family(n, k, multiplier=3, forcing=1):
    _, b, _, _ = cell(n, k, multiplier, forcing)
    return window_paths(n, k, b, multiplier, forcing)

def chain_run(n, k, multiplier=3, forcing=1):
    _, b, _, j = cell(n, k, multiplier, forcing)
    s = family(n, k, multiplier, forcing)
    nxt = {a: step(a, multiplier, forcing) for a in s}
    edges = {a: x for a, x in nxt.items() if x in s}
    incoming = {x: a for a, x in edges.items()}
    check(len(incoming) == len(edges), 'len(incoming) == len(edges)')
    sources = sorted(set(s) - set(incoming))
    seen = set()
    chains = []
    for a in sources:
        chain = []
        x = a
        while x in s:
            check(x not in seen and s[x] != 0, 'x not in seen and s[x] != 0')
            seen.add(x)
            chain.append(x)
            x = nxt[x]
        check(len(chain) <= j, 'len(chain) <= j')
        check(s[chain[-1]] % 2, 's[chain[-1]] % 2')
        for depth, x in enumerate(reversed(chain)):
            check((abs(s[x]) & -abs(s[x])).bit_length() - 1 == depth, '(abs(s[x]) & -abs(s[x])).bit_length() - 1 == depth')
        chains.append(chain)
    cycles = []
    for a in sorted(set(s) - seen):
        if a in seen:
            continue
        cycle = []
        x = a
        while x not in seen:
            check(s[x] == 0 and x in edges, 's[x] == 0 and x in edges')
            seen.add(x)
            cycle.append(x)
            x = edges[x]
        check(x == a, 'x == a')
        cycles.append(cycle)
    check(seen == set(s), 'seen == set(s)')
    z = sum(map(len, cycles))
    counts = Counter(map(len, chains))
    current = set(s)
    profile = []
    for depth in range(j + 2):
        profile.append(len(current))
        check(len(current) == z + sum((max(length - depth, 0) * count for length, count in counts.items())), 'len(current) == z + sum((max(length - depth, 0) * count for length, count in counts.items()))')
        current = {a for a in s if nxt[a] in current}
    check(z == sum((delta == 0 for delta in s.values())), 'z == sum((delta == 0 for delta in s.values()))')
    check(profile[j] == z, 'profile[j] == z')
    for length in range(1, j + 1):
        check(counts[length] == profile[length - 1] - 2 * profile[length] + profile[length + 1], 'counts[length] == profile[length - 1] - 2 * profile[length] + profile[length + 1]')
    terminal = {chain[-1] for chain in chains}
    check(terminal == {a for a, delta in s.items() if delta % 2}, 'terminal == {a for a, delta in s.items() if delta % 2}')
    check(len(s) - z <= j * len(terminal), 'len(s) - z <= j * len(terminal)')
    record = {'cell': [n, k, multiplier, forcing], 'B': b, 'J': j, 'C': profile, 'finite_chain_lengths': dict(sorted(counts.items())), 'terminal_count': len(terminal), 'zero_points': z, 'cycles': cycles}
    if (n, k, multiplier, forcing) == (35, 20, 3, 1):
        chain = next((chain for chain in chains if 2290 in chain))
        check(chain == [2290, 1145, 1718, 859, 1289, 1934, 967, 1451, 2177, 3266, 1633, 2450], 'chain == [2290, 1145, 1718, 859, 1289, 1934, 967, 1451, 2177, 3266, 1633, 2450]')
        check(s[chain[0]] == -2048 and s[chain[-1]] == -2187, 's[chain[0]] == -2048 and s[chain[-1]] == -2187')
        check(nxt[chain[-1]] == 1225 and 1225 not in s, 'nxt[chain[-1]] == 1225 and 1225 not in s')
        check(dict(counts) == {1: 62, 2: 28, 3: 11, 4: 3, 5: 1, 6: 2, 12: 1}, 'dict(counts) == {1: 62, 2: 28, 3: 11, 4: 3, 5: 1, 6: 2, 12: 1}')
        record['named_chain'] = chain
        record['named_chain_displacements'] = [s[a] for a in chain]
    return record

def suppliers():
    row, s = transport_cell(46, 29)
    c, j = row['profile'], row['J']
    forward, backward = [set(s)], [set(s)]
    for _ in range(j):
        forward.append({a for a in s if step(a) in forward[-1]})
        backward.append({step(a) for a in backward[-1] if step(a) in s})
    violations = 0
    for u in range(1, j+1):
        check(len(forward[u]) == len(backward[u]) == c[u], 'joint-law marginals')
        for v in range(1, j+1-u):
            count = len(forward[u] & backward[v])
            check(count == c[u+v], 'exact joint survival identity')
            violations += count*c[0] > c[u]*c[v]
    check(violations == 58, 'all violating depth pairs in the named cell')
    check(c[6]*c[0] == 12448428 > 12361362 == c[1]*c[5],
          'product upper bound is false')
    large_tail = Counter(a % 3 for a in s if path(a, 45)[0][-1] % 2)
    check(large_tail == {0:6947, 1:6998, 2:6968},
          'complete (46,29) tail-odd residue counts')
    small = family(16, 10)
    counts = Counter(a % 3 for a in small if path(a, 15)[0][-1] % 2)
    check(counts == {0:8, 1:6, 2:9}, 'tail-odd residues do not admit cyclic pairing')
    components = [chain_run(*args) for args in [(35,20), (16,10), (27,17),
                  (3,2,3,-1), (11,7,3,-1), (7,3,5,1)]]
    long = components[0]
    check(long['C'][11]*2**11 > 2*long['C'][0], 'prefactor-two failure on bounded paths')
    states, word = path(2290, 35)
    check(sum(word) == 20 and states[-1] == 242 and max(states) == 3266
          and min(states) > 0 and max(states) < 3700, 'literal long-chain witness')
    return {'joint_violations': violations, 'tail_residues': dict(counts),
            'large_tail_residues': dict(large_tail),
            'components': components, 'long_path': states}
