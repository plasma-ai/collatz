"""First test of native input interpolation along positive unit transfers.

Every intermediate input may be any positive native odd integer, not
necessarily a complete-source block-boundary input. Both endpoint inputs
are 1 modulo 18 and have positive ordinary 22 predecessors.
"""

from heapq import heappop, heappush
from pathlib import Path
import json

from .arithmetic import need, rho, word

HERE = Path(__file__).resolve().parents[1] / 'output'


def native_replay(labels, x):
    for e in word(labels):
        t = 3 * x + 1
        need(t % (1 << e) == 0 and (t >> e) % 2 == 1, 'actual native positive phase')
        x = t >> e
    return x


def domain(n, S):
    a = tuple([0] * (n - (S + 1) // 2) + ([1] if S % 2 else []) + [2] * (S // 2))
    k, E = 2 * n + S, 4 * n + S
    M, v = 1 << (E + 1), 3**k
    if (1 << E) <= v:
        return None
    inverse = pow(v, -1, M)
    residues = {}

    def residue(t):
        if t not in residues:
            residues[t] = ((1 << E) - rho(word(t))) * inverse % M
        return residues[t]

    def boundary(t):
        r = residue(t)
        return next(r + j * M for j in range(9) if (r + j * M) % 18 == 1)

    X = boundary(a)
    best = {a: X}
    heap = [(X, a)]
    previous = {}
    edges = 0
    while heap:
        z, current = heappop(heap)
        if best[current] != z:
            continue
        for i in range(n - 1):
            if current[i] == 2 or current[i + 1] == 0:
                continue
            t = list(current)
            t[i] += 1
            t[i + 1] -= 1
            t = tuple(t)
            r = residue(t)
            nz = r + ((z - r) // M + 1) * M
            need(nz > z and nz > 0, 'least strictly larger positive native input')
            edges += 1
            if t not in best or nz < best[t]:
                best[t] = nz
                previous[t] = current
                heappush(heap, (nz, t))
    failures = []
    for b, required in best.items():
        if b == a:
            continue
        Y = boundary(b)
        if Y <= X:
            Y += ((X - Y) // (9 * M) + 1) * 9 * M
        if required > Y:
            failures.append((Y - X, b, Y, required))
    if not failures:
        return dict(n=n, S=S, vertices=len(best), edges=edges, failed=False)
    gap, b, Y, required = min(failures)
    need(X % 18 == Y % 18 == 1, 'both endpoints are full block-boundary integers')
    for z in (X, Y):
        before = (16 * z - 7) // 9
        need(
            9 * before == 16 * z - 7 and before > 0 and native_replay([0], before) == z,
            'positive ordinary common paired past',
        )
    left_end, right_end = native_replay(a, X), native_replay(b, Y)
    need(
        left_end < right_end,
        'order still holds: interpolation, not return order, is refuted',
    )
    path = [b]
    while path[-1] != a:
        path.append(previous[path[-1]])
    path.reverse()
    for left, right in zip(path, path[1:]):
        r = residue(right)
        need(
            best[right] == r + ((best[left] - r) // M + 1) * M,
            'displayed path attains the potential',
        )
    # A finite potential certificate: every legal edge from any vertex
    # has arrival no earlier than best[target]. This verifies the lower
    # bound for every path, independently of queue processing order.
    for current, z in best.items():
        for i in range(n - 1):
            if current[i] == 2 or current[i + 1] == 0:
                continue
            t = list(current)
            t[i] += 1
            t[i + 1] -= 1
            t = tuple(t)
            r = residue(t)
            nz = r + ((z - r) // M + 1) * M
            need(best[t] <= nz, 'all-edge potential lower bound')
    return dict(
        n=n,
        S=S,
        k=k,
        E=E,
        vertices=len(best),
        edges=edges,
        failed=True,
        a=''.join(map(str, a)),
        b=''.join(map(str, b)),
        X=X,
        Y=Y,
        input_gap=gap,
        least_interpolated_final_input=required,
        native_output_X=left_end,
        native_output_Y=right_end,
        modulus=M,
        shortest_path=[''.join(map(str, t)) for t in path],
        best_on_path=[best[t] for t in path],
        potential=[
            dict(labels=''.join(map(str, t)), residue=residue(t), least_input=best[t])
            for t in sorted(best)
        ],
    )


def main():
    out = []
    for n in range(3, 11):
        for S in range(3, 2 * n + 1, 3):
            record = domain(n, S)
            if record is not None:
                out.append(record)
                print(json.dumps(record), flush=True)
                if record['failed']:
                    (HERE / 'interpolation.json').write_text(
                        json.dumps(out, indent=2) + '\n'
                    )
                    return
    (HERE / 'interpolation.json').write_text(json.dumps(out, indent=2) + '\n')


if __name__ == '__main__':
    main()
