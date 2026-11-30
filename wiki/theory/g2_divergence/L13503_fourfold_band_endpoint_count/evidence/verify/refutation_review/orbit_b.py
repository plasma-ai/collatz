"""Sampled test of the rank argument of clause (b) of L13503.

On long orbit prefixes with pairwise distinct values (random odd starts below
2^200, followed until the value 1), random band systems with
L_(j+1) = rho * L_j, and random windows W of N consecutive indices, the program
counts D_0 (indices of W with value outside U) and the exceptional edges inside
W, and checks the bound "at most 4 D_0 + J exceptional edges" of section 10.
With rho >= 8 the bound must hold. A control with rho = 4.5, where one step can
pass to a higher band, must produce a violation, so the leg can fail.
Deterministic: a fixed linear congruential generator, no library randomness.
"""

import bisect
import sys

failures = []


def check(name, ok, detail=''):
    print(('  [ok] ' if ok else '  [FAIL] ') + name + (f'   {detail}' if detail else ''), flush=True)
    if not ok:
        failures.append(name)


state = 0x2545F4914F6CDD1D


def rnd(bits):
    global state
    out = 0
    for _ in range((bits + 31) // 32):
        state = (state * 6364136223846793005 + 1442695040888963407) % 2**64
        out = (out << 32) | (state >> 32)
    return out % (1 << bits)


def orbit(z):
    vals = [z]
    while vals[-1] != 1:
        n = 3 * vals[-1] + 1
        while n % 2 == 0:
            n //= 2
        vals.append(n)
    assert len(set(vals)) == len(vals)
    return vals


def trial(vals, rho_num, rho_den):
    i0 = rnd(20) % (len(vals) - 2)
    N = 2 + rnd(20) % (len(vals) - i0 - 1)
    W = vals[i0:i0 + N]
    top = max(W)
    L = 1 + rnd(8) % 64
    lows = []
    # build lower edges L_(j+1) = rho L_j (rational rho), stopping with 4 L_J <= X = 4 * top
    while 4 * L <= 4 * top:
        lows.append(L)
        L = -(-L * rho_num // rho_den)  # integer edges with ratio at least rho
    if not lows:
        return None

    def band(z):
        j = bisect.bisect_right(lows, z) - 1
        return j if j >= 0 and z < 4 * lows[j] else -1

    bs = [band(z) for z in W]
    D0 = sum(1 for b in bs if b < 0)
    exc = sum(1 for i in range(N - 1) if bs[i] < 0 or bs[i] != bs[i + 1])
    return exc, 4 * D0 + len(lows), D0, len(lows)


def main():
    orbits = [orbit(rnd(200) | 1) for _ in range(40)]
    print(f'    {len(orbits)} orbit prefixes, lengths {min(map(len, orbits))}..{max(map(len, orbits))}')
    for rho in ((8, 1), (9, 1), (41, 4)):
        worst = None
        tight = 0
        for _ in range(4000):
            res = trial(orbits[rnd(16) % len(orbits)], *rho)
            if res is None:
                continue
            exc, bound, D0, J = res
            worst = exc - bound if worst is None else max(worst, exc - bound)
            tight += exc == bound
        check(f'rho = {rho[0]}/{rho[1]}: exceptional edges in W <= 4 D_0 + J in 4000 trials',
              worst <= 0, f'max (exc - bound) = {worst}, equality in {tight} trials')
    worst = 0
    for _ in range(4000):
        res = trial(orbits[rnd(16) % len(orbits)], 9, 2)
        if res is not None:
            worst = max(worst, res[0] - res[1])
    check('control rho = 4.5: some window violates the bound (the factor 8 is used)', worst > 0,
          f'max (exc - bound) = {worst}')
    print('FAILURES:', failures if failures else 'none')
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
