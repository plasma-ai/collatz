#!/usr/bin/env python3
"""Independent reviewer leg for L22: a whole-number route.

Route
-----
No survivor tree, no affine (a, rho) state and no DP. Every integer
n in [1, 2^J] (a complete residue system mod 2^J) is iterated under
the literal shortcut map T(n) = n/2 or (3n + 1)/2, counting odd steps
a, until the first step j with 3^a < 2^j (that j is chi(n)) or until
j = J. At chi(n) = j the leg reads T^j(n) directly.

Why this proves the L22 audit for chi <= J
------------------------------------------
For a class first dipping at level j, its least member exceeding 1,
n_min, lies in [2, 2^j + 1]; it is <= 2^J unless j = J and the
residue is 1, and residue 1 first dips at level 2 only. So every
n_min with j <= J is scanned, and the descent event at n_min is read
as T^j(n_min) < n_min. The margin n d - rho of the frozen proof equals
2^j (n - T^j(n)) since T^j(n) = (3^a n + rho)/2^j, and it is strictly
increasing along a class. The class count at level j is the count of
scanned n with chi(n) = j divided by 2^(J - j), which must divide
exactly. The members of a level-j class with 1 < n <= 2^j + 1 are
exactly its n_min, so the per-level minimum margin is the minimum of
2^j (n - T^j(n)) over scanned n with 1 < n <= 2^j + 1 and chi(n) = j.

Checks (J = 30 full, J = 20 quick)
----------------------------------
1. Every scanned n > 1 with chi(n) <= J has T^chi(n)(n) < n.
   Failing input: n = 1, which the scan admits and must find as the
   one and only n with T^chi(n)(n) >= n, with margin exactly 0.
2. Per-level class counts divide exactly; the realized levels are the
   Beatty levels {bitlength(3^a)} <= J; at J = 30 the total is
   1,166,059 over 19 levels.
3. Per-level minimum margins: 2 at j = 1, 4 at j = 2, 438,272 at
   j = 12, 303,104 at j = 13 and, at J = 30, 24,159,191,040 at j = 29.
4. Cross-check against L21 (i): the scanned n with chi(n) > 20 number
   N3(20) * 2^(J - 20) with N3(20) = 27,328.
5. The frozen proof's sentence that the per-level counts equal the
   survivor DP's f_(j-1)(a_j): a small DP over (j, a) built here is
   compared with the whole-number counts (the counts themselves are
   not derived from it).
6. Engine check: the numpy engine at J = 16 agrees with a plain
   Python big-integer loop over [1, 2^16] on every per-level count,
   per-level minimum and the set of non-descending n.

int64 headroom: n <= 2^30 and at most 30 steps give
T^j(n) < (3/2)^30 2^30 + 2^30 < 2^48 and margins < 2^60.

Rerun from the repository root:
  .venv/bin/python <this file>           # J = 30, about a minute
  .venv/bin/python <this file> --quick   # J = 20
Exit 0 iff every check passes.
"""

import argparse
import sys

import numpy as np

CHUNK = 1 << 22


def beatty_levels(jmax):
    """Levels floor(a log2 3) + 1 = bitlength(3^a) up to jmax."""
    return {(3 ** a).bit_length() for a in range(jmax + 1)} & set(
        range(1, jmax + 1))


def dp_prediction(jmax):
    """Per-level first-dip counts f_(j-1)(a_j) from a (j, a) DP."""
    survivors = {0: 1}
    predicted = {}
    for j in range(1, jmax + 1):
        nxt = {}
        for a, count in survivors.items():
            if 3 ** a < 2 ** j:
                predicted[j] = predicted.get(j, 0) + count
            else:
                nxt[a] = nxt.get(a, 0) + count
            nxt[a + 1] = nxt.get(a + 1, 0) + count
        survivors = nxt
    return predicted


def scan_numpy(jmax):
    """Whole-number scan of [1, 2^jmax]; numpy int64 engine."""
    pow3 = np.array([3 ** a for a in range(jmax + 1)], dtype=np.int64)
    counts = {}
    minima = {}
    bad = []
    undipped = 0
    top = 1 << jmax
    for lo in range(1, top + 1, CHUNK):
        n = np.arange(lo, min(lo + CHUNK, top + 1), dtype=np.int64)
        t = n.copy()
        a = np.zeros(n.shape, dtype=np.int64)
        for j in range(1, jmax + 1):
            odd = t & 1
            t = np.where(odd == 1, (3 * t + 1) >> 1, t >> 1)
            a += odd
            dip = pow3[a] < (1 << j)
            if dip.any():
                nd, td = n[dip], t[dip]
                counts[j] = counts.get(j, 0) + int(nd.size)
                fail = td >= nd
                if fail.any():
                    bad.extend((int(x), int(y) << j)
                               for x, y in zip(nd[fail], nd[fail] - td[fail]))
                least = (nd > 1) & (nd <= (1 << j) + 1)
                if least.any():
                    margin = int(((nd[least] - td[least]) << j).min())
                    if j not in minima or margin < minima[j]:
                        minima[j] = margin
                keep = ~dip
                n, t, a = n[keep], t[keep], a[keep]
            if n.size == 0:
                break
        undipped += int(n.size)
    return counts, minima, sorted(bad), undipped


def scan_python(jmax):
    """The same scan with plain Python integers (engine check)."""
    counts, minima, bad, undipped = {}, {}, [], 0
    for n in range(1, (1 << jmax) + 1):
        t, a = n, 0
        for j in range(1, jmax + 1):
            if t % 2:
                t, a = (3 * t + 1) // 2, a + 1
            else:
                t //= 2
            if 3 ** a < 2 ** j:
                counts[j] = counts.get(j, 0) + 1
                if t >= n:
                    bad.append((n, 2 ** j * (n - t)))
                if 1 < n <= 2 ** j + 1:
                    margin = 2 ** j * (n - t)
                    minima[j] = min(minima.get(j, margin), margin)
                break
        else:
            undipped += 1
    return counts, minima, bad, undipped


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--quick', action='store_true')
    jmax = 20 if parser.parse_args().quick else 30
    results = []

    def check(name, ok):
        results.append(ok)
        print(f"  [{'ok' if ok else 'FAIL'}] {name}")

    engine = scan_numpy(16)
    check('engine: numpy and plain Python scans of [1, 2^16] agree',
          engine == scan_python(16))

    counts, minima, bad, undipped = scan_numpy(jmax)
    check(f'descent at chi for every 1 < n <= 2^{jmax} with chi <= '
          f'{jmax}; the only non-descending n is 1, margin exactly 0',
          bad == [(1, 0)])
    classes = {}
    exact = True
    for j, c in counts.items():
        q, r = divmod(c, 1 << (jmax - j))
        exact = exact and r == 0
        classes[j] = q
    check('per-level counts divide exactly into residue classes', exact)
    check(f'realized levels are the Beatty levels <= {jmax} '
          f'({len(classes)} levels)', set(classes) == beatty_levels(jmax))
    total = sum(classes.values())
    if jmax == 30:
        check('total classes = 1,166,059 over 19 levels',
              total == 1166059 and len(classes) == 19)
    anchors = {1: 2, 2: 4, 12: 438272, 13: 303104, 29: 24159191040}
    for j, m in anchors.items():
        if j <= jmax:
            check(f'minimum margin at level {j} = {m:,}',
                  minima.get(j) == m)
    check('per-level counts equal the survivor DP prediction '
          'f_(j-1)(a_j)', classes == dp_prediction(jmax))
    above_20 = undipped + sum(c for j, c in counts.items() if j > 20)
    check('L21 cross-check: #{n : chi(n) > 20} = 27,328 * 2^(J - 20)',
          above_20 == 27328 << (jmax - 20))
    print(f'  levels and class counts: {dict(sorted(classes.items()))}')
    print(f'  total classes: {total:,}')
    print(f'  per-level minimum margins: {dict(sorted(minima.items()))}')
    print('ALL CHECKS PASS' if all(results) else 'SOME CHECK FAILED')
    sys.exit(0 if all(results) else 1)


if __name__ == '__main__':
    main()
