"""Exact arithmetic evidence for template credit."""

from pathlib import Path
from tools import Checker


def check(outdir: Path) -> None:
    """Replay exact native arithmetic; finite tests do not prove a global floor."""
    checker = Checker(quiet=True)

    def _require(ok: bool, name: str) -> None:
        if not checker.check(name, ok):
            raise ValueError(name)

    from itertools import product
    from pathlib import Path
    import json

    P, Q = (243, 128)
    OUT = outdir

    def aff(word):
        pp = qq = 1
        D = 0
        for d in word:
            D = P * D + d * qq
            pp *= P
            qq *= Q
        return (pp, qq, D)

    def pred(t):
        d = -Q * t % P
        return (Q * t + d) // P if d in (8, 9) else None

    def nextedge(t):
        d = 8 if t % 128 == 88 else 9 if t % 128 == 19 else None
        return (None, None) if d is None else (d, (P * t - d) // Q)

    def literal_root(word):
        pp, qq, D = aff(word)
        rho = D * pow(pp, -1, qq) % qq
        for j in range(P):
            t = rho + qq * j
            if t > 0 and pred(t) is None:
                break
        else:
            raise AssertionError('root lift missing')
        start = t
        states = [t]
        for d in word:
            dd, u = nextedge(t)
            _require(dd == d, 'dd == d')
            n = 36 * t - 5
            for b in '1101110' if d == 8 else '1110110':
                _require(n > 1 and n % 2 == int(b), 'n > 1 and n % 2 == int(b)')
                n = (3 * n + 1) // 2 if n % 2 else n // 2
            _require(n == 36 * u - 5, 'n == 36 * u - 5')
            t = u
            states.append(t)
        return (start, states)

    def periodic_credit(t, K):
        best = 0
        witness = None
        for ell in range(1, K + 1):
            for w in product((8, 9), repeat=ell):
                pp, qq, D = aff(w)
                z = (pp - qq) * t - D
                _require(z > 0, 'z > 0')
                v = (z & -z).bit_length() - 1
                credit = v // 7
                if credit > best:
                    best = credit
                    witness = w
        return (best, witness)

    def online_credit(t, K):
        start_bits = t.bit_length()
        word = []
        pi = []
        while True:
            d, nxt = nextedge(t)
            if d is None:
                return len(word)
            word.append(d)
            if len(word) == 1:
                pi.append(0)
            else:
                j = pi[-1]
                while j and word[j] != d:
                    j = pi[j - 1]
                if word[j] == d:
                    j += 1
                pi.append(j)
            if len(word) - pi[-1] > K:
                return len(word) - 1
            t = nxt
            _require(
                len(word) <= (8 * K + start_bits + 10) // 7 + 2,
                'len(word) <= (8 * K + start_bits + 10) // 7 + 2',
            )

    rows = []
    for K in (1, 2, 3, 4, 5, 6):
        N = K + 201
        s, states = literal_root((9,) + (8,) * N)
        t = states[1]
        fs, ws = periodic_credit(s, K)
        ft, wt = periodic_credit(t, K)
        _require(fs == K and ft >= N, 'fs == K and ft >= N')
        h = s.bit_length()
        Rs = (s**100).bit_length()
        Rt = (t**100).bit_length() - 200
        Xs = Rs + 100 * h * h + fs
        Xt = Rt + 100 * h * h + ft
        _require(Xs > 0 and Xt > Xs, 'Xs > 0 and Xt > Xs')
        start_bits = s.bit_length()
        _require(online_credit(s, K) == fs, 'online_credit(s, K) == fs')
        start_bits = t.bit_length()
        _require(online_credit(t, K) == ft, 'online_credit(t, K) == ft')
        rows.append(
            {
                'K': K,
                'N': N,
                'root': s,
                'successor': t,
                'root_bits': h,
                'credit_source': fs,
                'credit_target': ft,
                'raw_clock_drop': Rs - Rt,
                'rank_drop': Xs - Xt,
                'target_template': wt,
            }
        )
    checks = 0
    for word in (
        (8, 9) * 8,
        (9, 8, 8, 9) * 5,
        (8,) * 20,
        tuple((9 - j.bit_count() % 2 for j in range(20))),
    ):
        s, states = literal_root(word)
        for t in states[:5]:
            for K in range(1, 7):
                start_bits = t.bit_length()
                _require(
                    online_credit(t, K) == periodic_credit(t, K)[0],
                    'online_credit(t, K) == periodic_credit(t, K)[0]',
                )
                checks += 1
    res = {'counterexamples': rows, 'online_exact_checks': checks}
    (OUT / 'template_credit.json').write_text(json.dumps(res, indent=2) + '\n')
    print(
        json.dumps(
            {
                'counterexamples': [
                    {k: v for k, v in r.items() if k not in ('root', 'successor')}
                    for r in rows
                ],
                'online_exact_checks': checks,
            },
            indent=2,
        )
    )
    if checker.finish():
        raise ValueError('failed exact checks')
