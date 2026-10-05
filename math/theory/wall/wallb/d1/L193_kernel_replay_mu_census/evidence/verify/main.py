"""Independent second route for L193's census table: forward scan.

The census in evidence/main.py enumerates the word space and works
backward from v_r = 1. This leg re-derives the same table by the
opposite route — a forward scan over odd starting values — and
compares the two tables cell-for-cell. The scan is complete in
range: on a realized chain of class (r, E, c) the partial letter
sums obey s_i <= E - (r - i), so every numerator term is at most
3^(r-1-i) 2^(E-r+i) and rho <= 3^r 2^(E-r); the margin identity
3^r v_0 = 2^E - c rho then gives v_0 <= 2^E/3^r + 2^(E-r) < 2^E,
so scanning odd v_0 < 2^E sees every class member.

Both routes are re-derived in this file (self-contained; nothing
imported from any other claim's evidence):

R1  forward scan: for each odd v_0 < 2^(E_max) and each sign, run
    up to 4 forced odd steps (q v + c = 2^e v', e = v_2(q v + c));
    every visit to 1 at step r with letter sum E <= E_max realizes
    class (r, E, c); minimize the chain numerator rho per class.
R2  backward cascade: the word-space enumeration of main.py,
    recomputed here.
R3  the two tables agree cell-for-cell — same realized class set,
    same minimum rho, same witness word and v_0 on every class.
R4  census counts and headline cells re-checked on the scan table.

Runtime: --quick (E <= 14) < 2 s; full (E <= 20) < 60 s.
Exit 0 = all checks pass.
"""

from tools import Checker, evidence_parser, v2

arguments = evidence_parser(
    "Verify L193's census table by an independent forward scan over "
    'odd starting values and compare it cell-for-cell against the '
    'backward divisibility cascade.'
).parse_args()
checker = Checker()

E_MAX = 14 if arguments.quick else 20
R_MAX = 4
COUNTS = (25, 25, 21, 71) if arguments.quick else (43, 43, 27, 113)


def check(label, ok):
    checker.check(label, ok)


def rho_of(word, r):
    total, s = 0, 0
    for i, e in enumerate(word):
        total += 3 ** (r - 1 - i) * (1 << s)
        s += e
    return total


def scan_table():
    """Forward scan over odd v_0 < 2^E_MAX, both signs."""
    table = {}
    for v0 in range(1, 1 << E_MAX, 2):
        for c in (1, -1):
            v, word, total = v0, [], 0
            for r in range(1, R_MAX + 1):
                m = 3 * v + c
                e = v2(m)
                v = m >> e
                word.append(e)
                total += e
                if total > E_MAX:
                    break
                if v == 1:
                    key = (r, total, c)
                    rho = rho_of(word, r)
                    if key not in table or rho < table[key][0]:
                        table[key] = (rho, tuple(word), v0)
    return table


def cascade_table():
    """Backward divisibility cascade (main.py's route, recomputed)."""
    def compositions(total, parts):
        if parts == 1:
            yield (total,)
            return
        for first in range(1, total - parts + 2):
            for rest in compositions(total - first, parts - 1):
                yield (first,) + rest

    def backward_v0(word, c):
        v = 1
        for e in reversed(word):
            num = (1 << e) * v - c
            if num % 3:
                return None
            v = num // 3
            if v <= 0 or v % 2 == 0:
                return None
        return v

    table = {}
    for r in range(1, R_MAX + 1):
        for E in range(1, E_MAX + 1):
            for c in (1, -1):
                best = None
                for word in compositions(E, r):
                    v0 = backward_v0(word, c)
                    if v0 is None:
                        continue
                    rho = rho_of(word, r)
                    if best is None or rho < best[0]:
                        best = (rho, word, v0)
                if best:
                    table[(r, E, c)] = best
    return table


def main():
    check('completeness bound certificate: rho <= 3^r 2^(E-r) gives '
          'v_0 <= 2^E/3^r + 2^(E-r) < 2^E',
          all(2 ** E // 3 ** r + 2 ** (E - r) < 2 ** E
              for r in range(1, R_MAX + 1) for E in range(r, E_MAX + 1)))
    scan = scan_table()
    cascade = cascade_table()
    check('R3 same realized class set on both routes',
          set(scan) == set(cascade))
    check('R3 same minimum rho, witness word and v_0 on every class',
          all(scan[key] == cascade[key] for key in scan))
    both = [(r, E) for r in range(1, R_MAX + 1)
            for E in range(1, E_MAX + 1)
            if (r, E, 1) in scan and (r, E, -1) in scan]
    diff = [k for k in both
            if scan[(k[0], k[1], 1)][0] != scan[(k[0], k[1], -1)][0]]
    one_only = sum(1 for r in range(1, R_MAX + 1)
                   for E in range(1, E_MAX + 1)
                   if ((r, E, 1) in scan) != ((r, E, -1) in scan))
    check(f'R4 scan-table census counts at E <= {E_MAX}: '
          f'{COUNTS[0]} / {COUNTS[1]} / {COUNTS[2]} over {COUNTS[3]} '
          'realized classes',
          (len(both), len(diff), one_only, len(scan)) == COUNTS)
    check('R4 headline cells on the scan table: 7 / 11, 7 / 11, 79 / 29',
          (scan[(2, 4, 1)][0], scan[(2, 4, -1)][0],
           scan[(2, 10, 1)][0], scan[(2, 10, -1)][0],
           scan[(3, 10, 1)][0], scan[(3, 10, -1)][0])
          == (7, 11, 7, 11, 79, 29))
    checker.summary()


if __name__ == '__main__':
    main()
