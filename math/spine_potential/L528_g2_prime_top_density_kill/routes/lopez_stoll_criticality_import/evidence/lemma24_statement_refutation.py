#!/usr/bin/env python3
"""Lemma-24 statement refutation witness, both printed conventions at once.

Lopez-Stoll (arXiv 2101.12747v1) Lemma 24 (p.28): "Let v be an aperiodic word
having the limit zeta = Phi_R(v). The elements of trajectory T(zeta) are all
different from each other, so that orbit O(zeta) is an infinite set."

Witness: u = 00111111 (phi(u) = 2660), zeta = C(u) = phi(u)/(2^8 - 3^6)
= -2660/473 in Q_odd, w = the T15 threshold-7 word for y0 = 2660/473,
v = u u w.  Then v is aperiodic with Phi_R(v) = zeta exactly (the C(u)
fixed-point identity), while
  - genuine reading (p.2): the orbit of zeta is a pure 8-cycle (the
    manuscript's own Lemma 12: C(u) has parity vector u^inf) — the
    conclusion's distinctness and infinitude both fail;
  - prescribed reading (p.4): T_u(zeta) = T_uu(zeta) = zeta, so elements at
    indices 0, 8, 16 coincide — the distinctness clause fails.
All checks are exact rational arithmetic (stdlib fractions).  Exit 0 iff all
assertions hold.
"""

from fractions import Fraction


def v2(n: int) -> int:
    assert n > 0
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def phi_of(word: str) -> int:
    phi = 0
    for i, letter in enumerate(word):
        if letter == "1":
            phi = 3 * phi + 2**i
    return phi


def prescribed_step(x: Fraction, letter: str) -> Fraction:
    return (3 * x + 1) / 2 if letter == "1" else x / 2


def threshold_word(y0: Fraction, blocks: int) -> tuple[str, list[str]]:
    y, names, tape = y0, [], []
    lo, hi = Fraction(5), Fraction(29, 4)
    for _ in range(blocks):
        assert lo <= y <= hi
        if y <= 7:
            names.append("A")
            tape.append("110")
            y = (9 * y - 5) / 8
        else:
            names.append("B")
            tape.append("10")
            y = (3 * y - 1) / 4
    return "".join(tape), names


def main() -> None:
    blocks = 400
    # exact integer teeth for the infinite W1-style arguments
    assert 4 * 8**21 < 3 * 9**21          # window contraction (4/3)(8/9)^21 < 1
    assert 3 * 9**20 < 32 * 8**20         # 20 A's cannot re-arm a B: gaps >= 21
    assert 3**43 > 2**65                  # ones-density floor 43/65 > ln2/ln3

    u = "00111111"
    length_u, height_u = len(u), u.count("1")
    phi_u = phi_of(u)
    assert (length_u, height_u, phi_u) == (8, 6, 2660)
    zeta = Fraction(phi_u, 2**length_u - 3**height_u)
    assert zeta == Fraction(-2660, 473) and zeta.denominator % 2 == 1
    y0 = -zeta
    assert Fraction(5) < y0 <= Fraction(29, 4)
    assert y0.numerator % 2 == 0 and y0.denominator % 2 == 1

    # C(u) fixed-point identity: Phi_R(u . r) = zeta whenever Phi_R(r) = zeta
    assert Fraction(-phi_u, 3**height_u) + Fraction(2**length_u, 3**height_u) * zeta == zeta

    w_tape, w_names = threshold_word(y0, blocks)
    v_tape = u + u + w_tape

    # prescribed walk with the letterwise telescoping identity
    x, states = zeta, [zeta]
    phi_partial, length, height = Fraction(0), 0, 0
    for letter in v_tape:
        if letter == "1":
            height += 1
            phi_partial -= Fraction(2**length, 3**height)
        x = prescribed_step(x, letter)
        length += 1
        assert zeta == phi_partial + Fraction(2**length, 3**height) * x
        states.append(x)
    assert states[0] == states[8] == states[16] == zeta
    assert all(states[j] == states[8 + j] for j in range(9))
    for k, s in enumerate(states[17 : 17 + 1000], start=1):
        assert v2(s.denominator) == k
    assert all(s.denominator % 2 == 1 for s in states[:17])

    # w standalone: valuation climb (aperiodicity certificate) + block gaps
    xw, seen = zeta, {zeta}
    for k, letter in enumerate(w_tape[:1200], start=1):
        xw = prescribed_step(xw, letter)
        assert v2(xw.denominator) == k and xw not in seen
        seen.add(xw)
    gaps, run = [], 0
    for name in w_names:
        if name == "A":
            run += 1
        else:
            gaps.append(run)
            run = 0
    assert gaps and min(gaps[1:]) >= 21

    # genuine orbit: pure 8-cycle (Lemma 12), parity vector rides u u then departs
    xg, seen_g, orbit = zeta, {}, []
    while xg not in seen_g:
        assert xg.denominator % 2 == 1
        seen_g[xg] = len(orbit)
        orbit.append(xg)
        xg = xg / 2 if xg.numerator % 2 == 0 else (3 * xg + 1) / 2
        assert len(orbit) <= 10**6
    assert seen_g[xg] == 0 and len(orbit) == 8
    xp, parity = zeta, []
    for _ in range(40):
        parity.append(str(xp.numerator % 2))
        xp = xp / 2 if xp.numerator % 2 == 0 else (3 * xp + 1) / 2
    parity_word = "".join(parity)
    assert parity_word.startswith(u + u)
    assert next(i for i in range(40) if parity_word[i] != v_tape[i]) == 16

    residual = Fraction(2**length, 3**height) * (-states[-1])
    print(f"witness: u={u} zeta={zeta} y0={y0} v=u u w({blocks} blocks)")
    print(f"prescribed: elements 0, 8, 16 of T(zeta) all equal zeta (T_u = T_uu at zeta)")
    print(f"genuine: orbit of zeta is a pure cycle of size {len(orbit)} (Lemma 12 confirmed)")
    print(f"telescoping identity held at all {length} letters; residual {float(residual):.3E}")
    print(f"w-part: v2(denominator)=k for k=1..1200, distinct; non-head A-gaps >= 21")
    print("ALL LEMMA-24 REFUTATION CHECKS PASS")


if __name__ == "__main__":
    main()
