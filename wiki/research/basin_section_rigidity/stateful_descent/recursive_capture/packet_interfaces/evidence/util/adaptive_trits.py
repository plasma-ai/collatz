"""Heuristic macro search, with exact certificates and explicit discarded states.

Each level applies P^t U or P^t V for t in {0,1,2}, optionally plus 3j.
Beam truncation is NEVER an exhaustion certificate. Every accepted word is
independently replayed on a CRT representative and on its affine coefficients.
"""

from pathlib import Path
import json, sys, time
from early_trits import original_mod

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
ROOT = next(
    (p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').exists())
)
SOURCE = ROOT / Path(
    'wiki/research/basin_section_rigidity/stateful_descent/recursive_capture/variable_runs/evidence/assets/joint_stress.json'
)


def replay(h, clock, A, word):
    af = clock
    bf = 3 * (clock // 2) + clock % 2
    center = -4 if clock % 2 else -3
    nmod = original_mod(h, A)
    mod = 3**A
    binary = 2 ** (bf + 3)
    nrep = nmod + mod * ((-3 - nmod) * pow(mod, -1, binary) % binary)
    if not nrep:
        nrep += mod * binary

    def step(x):
        if x % 2:
            return ((3 * x + 1) // 2, 'o')
        if x % 4 == 0:
            return (3 * x // 4, 'u')
        return ((x - 2) // 4, 'p')

    x = nrep
    for ch in 'ou' * (clock // 2) + ('o' if clock % 2 else ''):
        x, actual = step(x)
        if not actual == ch:
            raise ValueError('Exact arithmetic obligation failed: actual == ch')
    meeting = x
    e = f = c = 0
    for ch in word:
        if ch == 'P':
            x = 4 * x + 2
            c = 4 * c + 2 * 3**f
            e += 2
        elif ch == 'U':
            if not x % 3 == 0:
                raise ValueError('Exact arithmetic obligation failed: x % 3 == 0')
            x = 4 * x // 3
            c *= 4
            e += 2
            f += 1
        else:
            if not x % 3 == 2:
                raise ValueError('Exact arithmetic obligation failed: x % 3 == 2')
            x = (2 * x - 1) // 3
            c = 2 * c - 3**f
            e += 1
            f += 1
    num, den = (3**af * 2**e, 2**bf * 3**f)
    constant = 3 * num + 2**bf * (center * 2**e + c)
    if not den * x == num * nrep + constant:
        raise ValueError(
            'Exact arithmetic obligation failed: den * x == num * nrep + constant'
        )
    y = x
    for _ in word:
        y = step(y)[0]
    if not y == meeting:
        raise ValueError('Exact arithmetic obligation failed: y == meeting')
    if not num < den:
        raise ValueError('Exact arithmetic obligation failed: num < den')
    if not h + 1 > abs(constant).bit_length() + 1:
        raise ValueError(
            'Exact arithmetic obligation failed: h + 1 > abs(constant).bit_length() + 1'
        )
    return dict(
        word=word,
        e=e,
        f=f,
        c=c,
        numerator=num,
        denominator=den,
        constant=constant,
        nrep=nrep,
        mrep=x,
    )


def search(h, clock=0, A=256, beam=2000, extra=0):
    af = clock
    bf = 3 * (clock // 2) + clock % 2
    center = -4 if clock % 2 else -3
    p3 = [3**i for i in range(A + 1)]
    mod = p3[A]
    y = (3**af * (original_mod(h, A) + 3) * pow(2**bf, -1, mod) + center) % mod
    states = {y: (0, '')}
    visits = discarded = 0
    profile = []
    start = time.monotonic()
    for f in range(A):
        new = {}
        for y, (e, word) in states.items():
            visits += 1
            for ch in ('U', 'V'):
                target = 0 if ch == 'U' else 2
                t0 = (y - target) % 3
                for j in range(extra + 1):
                    t = t0 + 3 * j
                    z = (4**t * y + 2 * (4**t - 1) // 3) % p3[A - f]
                    if not z % 3 == target:
                        raise ValueError(
                            'Exact arithmetic obligation failed: z % 3 == target'
                        )
                    z = (4 * z // 3 if ch == 'U' else (2 * z - 1) // 3) % p3[A - f - 1]
                    ee = e + 2 * t + (2 if ch == 'U' else 1)
                    ww = word + 'P' * t + ch
                    if 3**af * 2**ee < 2**bf * p3[f + 1]:
                        cert = replay(h, clock, A, ww)
                        return dict(
                            status='paid',
                            clock=clock,
                            A=A,
                            beam=beam,
                            extra=extra,
                            visits=visits,
                            discarded=discarded,
                            profile=profile,
                            seconds=time.monotonic() - start,
                            certificate=cert,
                        )
                    if z not in new or ee < new[z][0]:
                        new[z] = (ee, ww)
        if len(new) > beam:
            discarded += len(new) - beam
            new = dict(sorted(new.items(), key=lambda row: (row[1][0], row[0]))[:beam])
        states = new
        if f % 16 == 15 or f == A - 1:
            best = min(states.values())[0]
            profile.append(dict(f=f + 1, e=best, states=len(states)))
    return dict(
        status='no_word_in_retained_beam',
        clock=clock,
        A=A,
        beam=beam,
        extra=extra,
        visits=visits,
        discarded=discarded,
        profile=profile,
        seconds=time.monotonic() - start,
    )


if __name__ == '__main__':
    h = next((row['h'] for row in json.loads(SOURCE.read_text()) if row['E'] == 32))
    A = int(sys.argv[1]) if len(sys.argv) > 1 else 256
    beam = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
    clocks = [int(x) for x in sys.argv[3:]] or [0, 1, 2, 4, 8]
    out = []
    for clock in clocks:
        ans = search(h, clock, A, beam)
        row = dict(h=h, answer=ans)
        out.append(row)
        print(json.dumps(row), flush=True)
    (HERE / f'adaptive_trits_{A}_{beam}.json').write_text(json.dumps(out, indent=2))
