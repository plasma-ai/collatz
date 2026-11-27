"""Original-preserving ternary queries along a symbolic packet spine."""

from pathlib import Path
import json, time, heapq, sys

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
ROOT = next(
    (p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').exists())
)
SOURCE = ROOT / Path(
    'wiki/research/basin_section_rigidity/stateful_descent/recursive_capture/variable_runs/evidence/assets/joint_stress.json'
)


def original_mod(h, A):
    return (pow(8, pow(2, h, 2 * 3 ** (A - 1)), 3**A) - 3) % 3**A


def search(h, clock, A, cap=300000):
    t = clock // 2
    af = 2 * t + clock % 2
    bf = 3 * t + clock % 2
    center = -4 if clock % 2 else -3
    p3 = [3**i for i in range(max(A, af) + 1)]
    nmod = original_mod(h, A)
    res = (pow(3, af, 3**A) * (nmod + 3) * pow(2**bf, -1, 3**A) + center) % 3**A
    heap = [(0, 0, res, 0, 0, '')]
    best = {(0, res): 0}
    serial = visits = 0
    start = time.monotonic()
    while heap:
        e, _, y, f, c, word = heapq.heappop(heap)
        if best.get((f, y)) != e:
            continue
        visits += 1
        if visits > cap:
            return dict(status='cap', visits=visits, seconds=time.monotonic() - start)
        if 3**af * 2**e < 2**bf * p3[f]:
            numerator = 3**af * 2**e
            denom = 2**bf * p3[f]
            constant = 3 * numerator + 2**bf * (center * 2**e + c)
            if h + 1 <= abs(constant).bit_length() + 1:
                raise ValueError('original-size domination')
            binary = 2 ** (bf + 3)
            nrep = nmod + 3**A * ((-3 - nmod) * pow(3**A, -1, binary) % binary)
            if not nrep:
                nrep += binary * 3**A
            x = nrep
            fword = 'ou' * t + ('o' if clock % 2 else '')

            def step(z):
                if z & 1:
                    return ((3 * z + 1) // 2, 'o')
                if z % 4 == 0:
                    return (3 * z // 4, 'u')
                return ((z - 2) // 4, 'p')

            for ch in fword:
                x, actual = step(x)
                if actual != ch:
                    raise ValueError('actual packet guard')
            join = x
            for ch in word:
                if ch == 'P':
                    x = 4 * x + 2
                elif ch == 'U':
                    if x % 3:
                        raise ValueError('actual U')
                    x = 4 * x // 3
                else:
                    if x % 3 != 2:
                        raise ValueError('actual V')
                    x = (2 * x - 1) // 3
            if denom * x != numerator * nrep + constant:
                raise ValueError('whole affine identity')
            z = x
            for _ in word:
                z = step(z)[0]
            if z != join:
                raise ValueError('common future replay')
            return dict(
                status='paid',
                e=e,
                f=f,
                c=c,
                word=word,
                numerator=numerator,
                denominator=denom,
                constant=constant,
                nrep=nrep,
                mrep=x,
                visits=visits,
                seconds=time.monotonic() - start,
            )
        if 3**af * 2 ** (e + A - f) >= 2**bf * p3[A]:
            continue
        succ = [(e + 2, (4 * y + 2) % p3[A - f], f, 4 * c + 2 * p3[f], word + 'P')]
        if f < A:
            if y % 3 == 0:
                succ.append(
                    (e + 2, 4 * y // 3 % p3[A - f - 1], f + 1, 4 * c, word + 'U')
                )
            if y % 3 == 2:
                succ.append(
                    (
                        e + 1,
                        (2 * y - 1) // 3 % p3[A - f - 1],
                        f + 1,
                        2 * c - p3[f],
                        word + 'V',
                    )
                )
        for ee, yy, ff, cc, ww in succ:
            key = (ff, yy)
            if best.get(key, 10**9) <= ee:
                continue
            best[key] = ee
            serial += 1
            heapq.heappush(heap, (ee, serial, yy, ff, cc, ww))
    return dict(
        status='exhausted_slope_query', visits=visits, seconds=time.monotonic() - start
    )


if __name__ == '__main__':
    cases = json.loads(SOURCE.read_text())
    out = []
    chosen = [int(v) for v in sys.argv[1:]] or [5, 13, 32]
    for E in chosen:
        case = next((x for x in cases if x['E'] == E))
        for clock in range(9):
            A = E + clock + 12
            ans = search(case['h'], clock, A)
            row = dict(E=E, h=case['h'], clock=clock, A=A, answer=ans)
            out.append(row)
            print(json.dumps(row), flush=True)
            if ans['status'] == 'paid':
                break
    (HERE / ('early_trits_' + '_'.join(map(str, chosen)) + '.json')).write_text(
        json.dumps(out, indent=2)
    )
