#!/usr/bin/env python3
"""THEOREM W (the post-tape entry theorem): the executable face.

THEOREM W (candidate proof; the lead page beside this directory is the
statement of record).  For V >= 1 put D = ceil((V+7)/3).  Let u* in Z_2 be
the unique 2-adic integer with 9^{u*} = -7 (it exists because u -> 9^u is an
isometric bijection Z_2 -> 1 + 8 Z_2, since v2(log 9) = 3; and it is odd).
Let q range over the residue class

    q == (u* mod 2^{D+1}) + 2^D   (mod 2^{D+1}),

i.e. q == u* (mod 2^D) and q != u* (mod 2^{D+1}); all members are odd.
Then for n = 2^{2q} - 1 (bitlength 2q):

  (W1) the first pd anchor is p_0 = 0, unconditionally: B_0 = 6q strictly
       exceeds every later score (the (x+1)-telescoping ceiling);
  (W2) the orbit has NO anchor in (0, 2q+3): clocks 0..2q-1 are the seed's
       own depth-2q run, and v2(9^q - 1) = 3 exactly (LTE, q odd) makes
       clocks 2q, 2q+1, 2q+2 even;
  (W3) the anchor at clock 2q+3 -- value y = (9^q - 1)/8 -- has depth
       EXACTLY D:  v2(y+1) = v2(9^q + 7) - 3 = v2(q - u*) = D;
  (W4) hence Q_{p_0} >= 3D - 6 > V: the FIRST LINK of the whole-history
       chain is compliant at threshold V;
  (W5) every pd anchor other than p_0 sits at clock >= 2q+3 > 2q: POST-TAPE;
  (W6) the second pd anchor p_1 has depth >= D  (next-pd identity:
       3 delta_1 = Q_0 + 2 tau_0 >= (3D-6) + 6).

Fence: NOTHING here controls Q_{p_1}.  The theorem supplies the entry link
and the deep post-tape supply; link 2 is exactly the open pivot.

This driver:
  1. Hensel-computes u* and validates v2(9^u + 7) = 3 + v2(u - u*) on a range;
  2. builds family members for a ladder of V, checks (W2)-(W4)'s finite
     content by modular arithmetic (no orbit needed, q can be astronomical);
  3. fully executes small members' orbits and checks (W1)-(W6) plus the
     OBSERVED (not claimed) fate of link 2;
  4. runs mutation controls (wrong class / even q / D one short);
  5. demonstrates the m-block conditional chain (L600 THEOREM 1's mechanism)
     at V=1, D=3, m=3 and reports the realized post-tape compliant count.

Exact integer arithmetic; no third-party imports.  Runs from its own
directory with no arguments; writes only into ./output/; prints PASS lines
and exits 0 iff every check is green.  Expected runtime: a few seconds.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'output'
FAIL: list[str] = []


def check(name: str, ok: bool, detail: str = '') -> None:
    """Record and print one named verification check."""
    tag = 'PASS' if ok else 'FAIL'
    print(f'  [{tag}] {name}' + (f' -- {detail}' if detail else ''))
    if not ok:
        FAIL.append(name)


def v2(x: int) -> int:
    """Return the 2-adic valuation of a positive integer x."""
    return (x & -x).bit_length() - 1


def T(x: int) -> int:
    """Return one shortcut Collatz step on integer x."""
    return (3 * x + 1) // 2 if x & 1 else x // 2


def hensel_ustar(kbits: int) -> int:
    """Return u* mod 2^kbits with 9^{u*} == -7 (mod 2^{kbits+3}), bit by bit."""
    u = 1  # 9^1 = 9 == -7 (mod 16): v2(9+7) = 4  -> start u=1
    if (9 + 7) % 16 != 0:
        raise AssertionError('base congruence 9 + 7 == 0 (mod 16) failed')
    for k in range(1, kbits):
        # decide bit k of u*: need 9^u == -7 (mod 2^{k+4})
        m = 1 << (k + 4)
        if (pow(9, u, m) + 7) % m != 0:
            u += 1 << k
            if (pow(9, u, m) + 7) % m != 0:
                raise AssertionError(f'Hensel lift failed at k={k}, u={u}')
    return u


def part1() -> int:
    """Validate the 2-adic steering lemma v2(9^u + 7) = 3 + v2(u - u*)."""
    print('1. the 2-adic steering lemma, executed')
    K = 64
    ustar = hensel_ustar(K)
    ok = True
    for u in range(1, 2000, 2):  # odd u; even u have v2(9^u+7) = 3
        got = v2(9**u + 7)
        want = 3 + v2((u - ustar) % (1 << K))
        if got != want:
            ok = False
            break
    check(
        'v2(9^u + 7) = 3 + v2(u - u*) on odd u in [1, 2000)',
        ok,
        f'u* mod 2^16 = {ustar % (1 << 16)}',
    )
    for u in range(2, 2000, 2):
        if v2(9**u + 7) != 3:
            check('even u gives v2 = 3', False, f'u={u}')
            break
    else:
        check('even u gives v2(9^u + 7) = 3 exactly (so u* is odd)', True)
    return ustar


def family_member(V: int, ustar: int, index: int = 0) -> tuple[int, int]:
    """Return (D, q) for the index-th smallest member of THEOREM W's class."""
    D = -(-(V + 7) // 3)  # ceil
    mod = 1 << (D + 1)
    base = (ustar + (1 << D)) % mod
    if base == 0:
        base = mod
    return D, base + index * mod


def part2(ustar: int) -> None:
    """Check finite modular content (W2)-(W4) across a ladder of V."""
    print('2. family members: (W2)-(W4) finite content by modular arithmetic')
    for V in (1, 2, 5, 10, 20, 33, 50, 100, 1000):
        D, q = family_member(V, ustar)
        m = 1 << (D + 6)
        p9 = pow(9, q, m)
        dep = v2((p9 + 7) % m) - 3  # = v2(y+1), exact since < D+3.. guard
        ok = (
            q & 1 == 1
            and v2((p9 - 1) % m) == 3  # (W2): three even steps exactly
            and dep == D  # (W3): depth exactly D
            and 3 * D - 6 > V  # (W4): first link compliant
        )
        check(
            f'V={V}: q={q} (D={D})',
            ok,
            f'v2(9^q-1)={v2((p9 - 1) % m)} depth={dep} 3D-6={3 * D - 6}',
        )


def orbit_analysis(
    seed: int, cap: int = 2_000_000
) -> tuple[list[tuple[int, int, int]], list[int], list[int]]:
    """Run exact all-times pd/Q analysis to first 1 (plus tail cycles)."""
    xs, x = [seed], seed
    while xs[-1] != 1:
        x = T(x)
        xs.append(x)
        if len(xs) > cap:
            raise RuntimeError('orbit cap')
    for _ in range(6):
        x = T(x)
        xs.append(x)
    n = len(xs)
    a = [v2(z + 1) for z in xs]
    B = [3 * a[k] - 2 * k for k in range(n)]
    suf = [-(10**18)] * (n + 1)
    for k in range(n - 1, -1, -1):
        suf[k] = max(B[k], suf[k + 1])
    first_one = next(i for i, z in enumerate(xs) if z == 1)
    anchors = [k for k in range(n) if (xs[k] & 1) and (k == 0 or xs[k - 1] & 1 == 0)]
    pd_rows = []
    for r in anchors:
        if r > first_one:
            break
        d, e = a[r], r + a[r]
        if B[r] == suf[r]:
            q = max(0, suf[e + 1] + 2 * e)
            pd_rows.append((r, d, q))
    return pd_rows, anchors, a


def part3(ustar: int) -> None:
    """Verify full orbits of small family members against (W1)-(W6)."""
    print('3. full-orbit verification of small members (W1)-(W6) + link-2 watch')
    for V in (1, 2, 5, 10, 20):
        D, q = family_member(V, ustar)
        if 2 * q > 40000:
            print(f'  [SKIP] V={V}: q={q} too large for full-orbit here')
            continue
        n = (1 << (2 * q)) - 1
        pd_rows, anchors, a = orbit_analysis(n)
        p0 = pd_rows[0]
        # (W1) first pd anchor at clock 0
        w1 = p0[0] == 0 and p0[1] == 2 * q
        # (W2) no anchor strictly between 0 and 2q+3; anchor AT 2q+3
        w2 = [r for r in anchors if 0 < r < 2 * q + 3] == [] and (2 * q + 3) in anchors
        # (W3) that anchor's depth is exactly D
        w3 = a[2 * q + 3] == D
        # (W4) Q_{p_0} >= 3D-6 > V (first link compliant)
        w4 = p0[2] >= 3 * D - 6 > V
        # (W5) every pd anchor except p_0 post-tape
        w5 = all(r[0] >= 2 * q for r in pd_rows[1:])
        # (W6) second pd anchor depth >= D
        w6 = len(pd_rows) > 1 and pd_rows[1][1] >= D
        check(
            f'V={V} q={q}: (W1)-(W6)',
            w1 and w2 and w3 and w4 and w5 and w6,
            f'Q0={p0[2]} p1=(rho={pd_rows[1][0]},d={pd_rows[1][1]},Q={pd_rows[1][2]})',
        )
        # honest observation, not a claim: does link 2 comply here?
        link2 = pd_rows[1][2] > V
        k = 0
        while k < len(pd_rows) and pd_rows[k][2] > V:
            k += 1
        post = sum(1 for r in pd_rows[:k] if r[0] >= 2 * q)
        print(
            f'        observed: Q_p1={pd_rows[1][2]} (link2 {"complies" if link2 else "fails"}),'
            f' post-tape compliant k={post}'
        )


def part4(ustar: int) -> None:
    """Run mutation controls that must falsify the theorem's inequalities."""
    print("4. mutation controls (each must FAIL the theorem's inequalities)")
    V = 10
    D, q = family_member(V, ustar)
    m = 1 << (D + 6)
    # (m1) wrong class: q ~= u* mod 2^D  -> depth != D
    qbad = q + (1 << (D - 1))  # breaks the mod-2^D congruence, keeps parity
    dep_bad = v2((pow(9, qbad, m) + 7) % m) - 3
    check(
        'wrong-class mutation shifts the depth', dep_bad != D, f'depth={dep_bad} != {D}'
    )
    # (m2) even q: v2(9^q - 1) != 3 (the three-even-step prelude breaks)
    qe = q + 1
    check(
        'even-q mutation breaks the zero-anchor prelude',
        v2((pow(9, qe, m) - 1) % m) != 3,
        f'v2(9^q-1)={v2((pow(9, qe, m) - 1) % m)}',
    )
    # (m3) D one short never clears the bar: 3(D-1) - 6 <= V for every V
    ok = all(3 * (-(-(V2 + 7) // 3) - 1) - 6 <= V2 for V2 in range(1, 2000))
    check('D-1 never clears the compliance bar (bar is tight)', ok)


def part5() -> None:
    """Demonstrate the m-block conditional chain at V=1, D=3, m=3."""
    print('5. the m-block conditional chain (L600 THEOREM 1 mechanism), V=1 D=3 m=3')
    target = [1, 1, 1, 0] * 3  # (1^3 0)^3, H = 12
    H = len(target)
    found = None
    for q in range(1, 1 << H, 2):
        y = (9**q - 1) // 8
        if v2(9**q - 1) != 3:
            continue
        z = y
        good = True
        for t in range(H):
            if (z & 1) != target[t]:
                good = False
                break
            z = T(z)
        if good:
            found = q
            break
    check(
        'THEOREM 1 existence: odd q < 2^H realizing (1^3 0)^3 post-tape',
        found is not None,
        f'q={found}',
    )
    if found is None:
        return
    q = found
    n = (1 << (2 * q)) - 1
    pd_rows, anchors, a = orbit_analysis(n)
    designed = [2 * q + 3, 2 * q + 7, 2 * q + 11]
    deps = [a[t] for t in designed]
    pd_set = {r[0]: r for r in pd_rows}
    V = 1
    k = 0
    while k < len(pd_rows) and pd_rows[k][2] > V:
        k += 1
    post = [r for r in pd_rows[:k] if r[0] >= 2 * q]
    check(
        'designed anchors exist at 2q+3, 2q+7, 2q+11 with depth 3',
        all(t in anchors for t in designed) and deps == [3, 3, 3],
        f'q={q} depths={deps}',
    )
    print(
        f'        designed pd status: '
        f'{[(t, t in pd_set, pd_set.get(t, (0, 0, None))[2]) for t in designed]}'
    )
    print(
        f'        observed post-tape compliant k at V=1: {len(post)} '
        f'(rows {[(r[0] - 2 * q, r[1], r[2]) for r in post[:6]]} rel. clocks)'
    )


def main() -> None:
    """Execute all five THEOREM W verification parts and write status JSON."""
    print('THEOREM W DRIVER')
    ustar = part1()
    # precision guard: part2 goes up to D = 336, so extend u* well past it
    ustar = hensel_ustar(400)
    part2(ustar)
    part3(ustar)
    part4(ustar)
    part5()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'theorem_w_status.json').write_text(
        json.dumps({'failures': FAIL}, indent=2) + '\n'
    )
    if FAIL:
        print(f'THEOREM W DRIVER: {len(FAIL)} FAILURE(S): {FAIL}')
        sys.exit(1)
    print('THEOREM W DRIVER PASS')


if __name__ == '__main__':
    main()
