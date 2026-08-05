#!/usr/bin/env python3
"""CV3 (failed, recorded) and CV4 (the parity criterion) — CONVERGE 4.10.

CV3 as posed FAILS.  The greedy "choose d_{n+1} to violate exactness" word
degenerates: at every hop the valuation v = v_2(3^{d_n} b_n + 1) is 0, so
both depth choices violate and the rule never binds; the word drifts into the
constant depth-two neighbourhood (b_n = 3^{D_n} - 1, even), which the filed
periodic dichotomy already closes.  Diagnostic below, both for the greedy
rule and for its inverted twin.

CV4 salvages the reason.  v = 0 exactly when b_n is EVEN, and a mantissa is
odd by definition, so:

    PARITY CRITERION.  If b_N = [C_N 2^{-H_N}]_{3^{D_N}} is EVEN for
    infinitely many N, the word has no positive-integer realization; each
    even index certifies m_0 + S_N >= 2^{H_N} for any realizer.

Proof: a positive realization m_0 has b_N = m_N (the true mantissa) at every
N with 2^{H_N} > m_0 + S_N, and mantissas are odd.  Modulus 2 — the cheapest
form of the door's stabilization datum.  It is sufficient, not necessary
(mutation below).

Exact integers only.  Exit 0 iff every assertion passes.
"""

from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

OUT = Path(__file__).resolve().parent / "output" / "cv4_parity_criterion.json"


def v2(n: int) -> int:
    assert n != 0
    return (abs(n) & -abs(n)).bit_length() - 1


def walk(m0: int, d0: int, hops: int):
    x = (1 << d0) * m0 - 1
    depths, gaps, mant = [], [], []
    for _ in range(hops + 1):
        d = v2(x + 1)
        depths.append(d)
        mant.append((x + 1) >> d)
        for _ in range(d):
            x = (3 * x + 1) // 2
        g = 0
        while x % 2 == 0:
            x //= 2
            g += 1
        gaps.append(g)
    return depths, gaps, mant


def carry(depths, gaps, n):
    h = d = c = 0
    for j in range(n):
        c = 3 ** depths[j] * c + (1 << h) * ((1 << gaps[j]) - 1)
        d += depths[j]
        h += gaps[j] + depths[j + 1]
    return h, d, c


def b_of(h, d, c):
    return c * pow(1 << h, -1, 3**d) % 3**d


def macro_word(code: str):
    blk = lambda m: "10" + "110" * m
    macro = {"P": blk(3) + blk(4), "Q": blk(4) + blk(3)}
    word = "".join(macro[ch] for ch in code)
    depths, gaps, i = [], [], 0
    while i < len(word):
        j = i
        while j < len(word) and word[j] == "1":
            j += 1
        depths.append(j - i)
        z = j
        while z < len(word) and word[z] == "0":
            z += 1
        gaps.append(z - j)
        i = z
    return depths, gaps


def member_c_code(letters: int) -> str:
    code, run = "PQQQPQPPPPPP", 3
    while len(code) < letters:
        code += "P" * run + "Q"
        run += 1
    return code[:letters]


def cv3_failure(hops: int = 400) -> dict:
    """Both greedy rules degenerate: v = 0 at every hop, b even at every hop."""
    out = {}
    for rule in ("violate", "satisfy"):
        depths = [1, 2]
        h = d = c = 0
        vdist, pardist = Counter(), Counter()
        for n in range(1, hops + 1):
            c = 3 ** depths[n - 1] * c + (1 << h)
            d += depths[n - 1]
            h += 1 + depths[n]
            b = b_of(h, d, c)
            v = v2(3 ** depths[n] * b + 1)
            vdist[v] += 1
            pardist[b % 2] += 1
            if rule == "violate":
                options = [dd for dd in (1, 2) if 1 + dd != v]
                depths.append(options[0] if len(options) == 1 else 2)
            else:
                depths.append(v - 1 if v - 1 in (1, 2) else 2)
        # the closed form for the constant depth-two tail
        assert pardist[1] == 0, dict(pardist)
        assert set(vdist) == {0}, dict(vdist)
        out[rule] = {"v_distribution": dict(vdist),
                     "b_parity": dict(pardist),
                     "depth_one_count": sum(1 for x in depths[:hops]
                                            if x == 1)}
    print("CV3 FAILED (recorded): both greedy rules give v = 0 at all "
          f"{hops} hops and b_N even at all {hops} hops — the branch choice "
          "never binds and the word drifts to the constant depth-two "
          "neighbourhood already closed by the periodic dichotomy")
    return out


def cv4_constant_word(hops: int = 60) -> dict:
    """b_N = 3^{D_N} - 1 exactly on the constant depth-two gap-one word."""
    depths, gaps = [2] * (hops + 2), [1] * (hops + 1)
    for n in range(1, hops):
        h, d, c = carry(depths, gaps, n)
        assert b_of(h, d, c) == 3**d - 1
        assert (3**d - 1) % 2 == 0
    print(f"CV4 PASS closed form: on the constant depth-two word "
          f"b_N = 3^{{D_N}} - 1 (even) at all {hops - 1} indices — the "
          "parity criterion fires, correctly: its seed is the integer -1")
    return {"indices": hops - 1, "closed_form": "b_N = 3^{D_N} - 1"}


def cv4_realizable() -> dict:
    """Necessity: a positive realization forces b_N odd past the onset."""
    rows = []
    for m0 in (1, 27, 703, 1234567, (1 << 61) - 1, (1 << 130) + 7):
        hops = 60 + 3 * m0.bit_length()
        depths, gaps, mant = walk(m0, 1, hops)
        checked = 0
        for n in range(1, hops - 1):
            if gaps[n - 1] % 2 == 0:
                continue
            h, d, c = carry(depths, gaps, n)
            if (1 << h) <= m0 + Fraction(c, 3**d):
                continue
            b = b_of(h, d, c)
            assert b == mant[n]
            assert b % 2 == 1, (m0, n, b)
            checked += 1
        assert checked
        rows.append({"m0_bits": m0.bit_length(), "odd_indices": checked})
    print("CV4 PASS necessity: b_N is odd at every index past the onset on "
          f"{len(rows)} realizable seeds "
          f"({[r['odd_indices'] for r in rows]} indices) — the criterion "
          "never fires on a positive realization")
    return {"rows": rows}


def cv4_enemy() -> dict:
    """The live corner words: firing density and the certified seed floor."""
    rows = []
    for name, code in (("member_c", member_c_code(60)),
                       ("all_P", "P" * 60),
                       ("PQ_alternating", "PQ" * 30),
                       ("QP_alternating", "QP" * 30)):
        depths, gaps = macro_word(code)
        hops = min(len(depths) - 2, 400)
        even = tests = 0
        last_even_h = 0
        for n in range(1, hops):
            h, d, c = carry(depths, gaps, n)
            b = b_of(h, d, c)
            tests += 1
            if b % 2 == 0:
                even += 1
                last_even_h = max(last_even_h, h)
        h, d, c = carry(depths, gaps, hops - 1)
        rbar = (-c) * pow(3**d, -1, 1 << h) % (1 << h)
        assert even > 0
        # loose sanity: the parity certificate tracks the directly computed
        # least representative to within a few hops' worth of bits
        assert abs(last_even_h - rbar.bit_length()) <= 40, (
            last_even_h, rbar.bit_length())
        rows.append({"word": name, "tests": tests, "even_b": even,
                     "even_density": round(even / tests, 4),
                     "certified_floor_bits": last_even_h,
                     "least_rep_bits": rbar.bit_length(), "H": h,
                     "certificate_minus_least_rep_bits":
                         last_even_h - rbar.bit_length()})
    print("CV4 PASS on live corner words: b_N is even at density "
          + ", ".join(f"{r['word']} {r['even_density']}" for r in rows)
          + "; last-even certificate vs directly computed least "
          "representative (bits): "
          + ", ".join(f"{r['word']} 2^{r['certified_floor_bits']} vs "
                      f"{r['least_rep_bits']}" for r in rows))
    return {"rows": rows}


def cv4_mutation() -> dict:
    """Sufficient, not necessary: odd b_N does not imply realization."""
    depths, gaps = macro_word(member_c_code(60))
    odd_but_escaping = 0
    for n in range(1, min(len(depths) - 2, 300)):
        h, d, c = carry(depths, gaps, n)
        b = b_of(h, d, c)
        rbar = (-c) * pow(3**d, -1, 1 << h) % (1 << h)
        if b % 2 == 1 and rbar.bit_length() > 40:
            odd_but_escaping += 1
    assert odd_but_escaping > 0
    print(f"CV4 PASS mutation: {odd_but_escaping} indices of member c have "
          "b_N ODD while the least representative is already astronomically "
          "large — the parity criterion is sufficient, never necessary")
    return {"odd_but_escaping_indices": odd_but_escaping}


def main() -> int:
    report = {"CV3_failed": cv3_failure(),
              "CV4_constant_word": cv4_constant_word(),
              "CV4_necessity": cv4_realizable(),
              "CV4_enemy": cv4_enemy(),
              "CV4_mutation": cv4_mutation(),
              "result": "PASS"}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, indent=2) + "\n")
    print(f"ALL PASS wrote {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
