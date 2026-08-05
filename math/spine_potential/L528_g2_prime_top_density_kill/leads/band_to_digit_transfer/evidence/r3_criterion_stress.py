"""RESOLVE 4.10 — C3 quantitative criterion + CV1/CV2/CV4 checks, stressed
against ADAPTIVELY CHOSEN word sequences (the plan's RESOLVE charge: "stress
the criterion's uniformity clause against an adaptively chosen word
sequence — bar condition 4's honesty").

Written from the dossier/record STATEMENTS alone (QUANTITATIVE_CRITERION.md,
CONVERGENCE.md CV1/CV2/CV4); no attack/converge driver code read or reused.

Gap-one throughout (g_j = 1): H_{N+1} = H_N + 1 + d_{N+1},
C_{N+1} = 3^{d_N} C_N + 2^{H_N},  d_j in {1,2} (the corner grammar).

Per-hop checks on EVERY word processed (adversarial, named, planted):
  [C3-1]   Q_N a_N = rbar_N P_N + C_N (identity (1), integer form) and
           a_N > 0 integer.
  [C3-D]   dichotomy: high lift => rbar_N >= Q_N - S_N (integer form
           rbar*P >= Q*P - C); low lift => a_N canonical and, with
           L_min = ceil(log2(P/a)), rbar_N >= 2^{H-L_min} - S_N.
  [CV1]    F_best := H_N - L_min satisfies 2^F P <= Q a < 2^{F+1} P,
           i.e. F_best = floor(log2(rbar_N + S_N)) EXACTLY: the best
           anchored exponent saving IS the conclusion (engine = kill).
  [CV2]    b_N = [C_N 2^{-H_N}]_{P_N}: branch identity
           2^{1+d'} b_{N+1} = 3^d b_N + 1 + j_N 3^{D_{N+1}} with the UNIQUE
           j_N in [0, 2^{1+d'}) making the division exact; b_{N+1} in
           [1, P_{N+1}), EXACT_N := (v2(3^d b_N + 1) == 1 + d') iff
           (j_N == 0 and b_{N+1} odd).
  [CV2-T]  mantissa tracking: from sampled hops N0, the true orbit of
           x = 2^{d_{N0}} b_{N0} - 1 has mantissas == b_N exactly until the
           first EXACT failure, and diverges there.
  [INC]    increment dichotomy: rbar_{N+1} == rbar_N (mod 2^{H_N}),
           rbar monotone; t_N = (rbar_{N+1}-rbar_N)/2^{H_N} in Z_{>=0}.
  [CV4]    parity census of b_N; on planted realizable words b_N == m_N
           (odd) past onset and every even-b / EXACT-failure index carries
           the certificate m_0 + S_N >= 2^{H_N} (integer form).

Adversaries (the stress):
  MACRO ({P,Q} blocks, inside the FILED NT AND H2 corner family — the
  bar's adaptive class): min_rbar, max_rbar, dodge_parity (keep b odd),
  force_even (make b even), 45 blocks = 405 hops each.
  LETTER (depth-per-hop, strict NT-margin guard): dodge_parity, min_rbar.
Controls: member_c, all_P, PQ/QP alternating, constant d=2 (b_N = P_N - 1),
planted realizable orbits (searched), twin-realized words NOT included (the
plus-lane test; the twin control is the constant word, per the spec).

Usage: python r3_criterion_stress.py  (writes output/r3_criterion_stress.json)
"""

import json
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from resolve_common import (
    inv_mod,
    least_pos,
    named_corner_words,
    orbit_word,
    parse_parity,
    v2,
    P_BLOCK,
    Q_BLOCK,
)

OUT = Path(__file__).resolve().parent / "output" / "r3_criterion_stress.json"
report = {}
fails = []


def check(cond: bool, msg: str):
    if not cond:
        fails.append(msg)
        print(f"FAIL {msg}")


P_DEPTHS = parse_parity(P_BLOCK)[0]   # [1,2,2,2,1,2,2,2,2]
Q_DEPTHS = parse_parity(Q_BLOCK)[0]   # [1,2,2,2,2,1,2,2,2]
assert parse_parity(P_BLOCK)[1] == [1] * 9 and parse_parity(Q_BLOCK)[1] == [1] * 9


class Corner:
    """Gap-one corner word state, hop N = len(self.d) - 1."""

    def __init__(self, d0: int):
        self.d = [d0]
        self.D = 0
        self.H = 0
        self.C = 0

    def peek(self, d_next: int):
        """State (D', H', C') after appending d_next (one hop)."""
        dN = self.d[-1]
        return self.D + dN, self.H + 1 + d_next, 3 ** dN * self.C + (1 << self.H)

    def step(self, d_next: int):
        self.D, self.H, self.C = self.peek(d_next)
        self.d.append(d_next)


def b_of(D, H, C):
    P = 3 ** D
    return least_pos(C * inv_mod(pow(2, H, P), P), P)


def rbar_of(D, H, C):
    Q = 1 << H
    return least_pos(-C * inv_mod(3 ** D, Q), Q)


def ceil_log2_ratio(P: int, a: int) -> int:
    """L_min = max(0, ceil(log2(P/a)))."""
    L = 0
    while (a << L) < P:
        L += 1
    return L


def run_word(name: str, depths, check_tracking=True):
    """Full per-hop check battery over a fixed gap-one depth word."""
    n_hops = len(depths) - 1
    st = Corner(depths[0])
    S = Fraction(0)
    prev_rbar = None
    prev_H = None
    b_seq = []
    even_b = 0
    exact_fail = 0
    t_zero = 0
    t_pos = 0
    high = low = 0
    b_prev = None
    for N in range(1, n_hops + 1):
        Dp, Hp, Cp = st.peek(depths[N])
        S += Fraction(1 << st.H, 3 ** Dp)
        st.step(depths[N])
        D, H, C = st.D, st.H, st.C
        P, Q = 3 ** D, 1 << H
        assert S == Fraction(C, P)
        rbar = rbar_of(D, H, C)
        aN, rem = divmod(P * rbar + C, Q)
        check(rem == 0 and aN > 0, f"[C3-1] {name} N={N}")
        b = b_of(D, H, C)
        b_seq.append(b)
        if b % 2 == 0:
            even_b += 1
        # dichotomy + CV1
        if aN >= P:
            high += 1
            check(rbar * P >= Q * P - C, f"[C3-D high] {name} N={N}")
        else:
            low += 1
            check(aN == least_pos(C * inv_mod(Q % P, P), P),
                  f"[C3-D canon] {name} N={N}")
            L = ceil_log2_ratio(P, aN)
            check(rbar * P >= (1 << (H - L)) * P - C if H >= L else True,
                  f"[C3-D low] {name} N={N}")
            F = H - L
            check((1 << F) * P <= Q * aN < (1 << (F + 1)) * P,
                  f"[CV1] {name} N={N}")
        # increment dichotomy
        if prev_rbar is not None:
            check(rbar % (1 << prev_H) == prev_rbar % (1 << prev_H),
                  f"[INC cong] {name} N={N}")
            check(rbar >= prev_rbar, f"[INC mono] {name} N={N}")
            t, trem = divmod(rbar - prev_rbar, 1 << prev_H)
            check(trem == 0, f"[INC t] {name} N={N}")
            if t == 0:
                t_zero += 1
            else:
                t_pos += 1
        prev_rbar, prev_H = rbar, H
        # CV2 branch identity (needs previous hop's b)
        if b_prev is not None:
            dN_1, dN = depths[N - 1], depths[N]
            mod = 1 << (1 + dN)
            num0 = 3 ** dN_1 * b_prev + 1
            jN = (-num0 * inv_mod(3 ** D % mod, mod)) % mod
            num = num0 + jN * 3 ** D
            q, qrem = divmod(num, mod)
            check(qrem == 0, f"[CV2 div] {name} N={N}")
            check(q == b, f"[CV2 identity] {name} N={N}")
            check(1 <= b < P, f"[CV2 range] {name} N={N}")
            exact = v2(num0) == 1 + dN if num0 != 0 else False
            check(exact == (jN == 0 and b % 2 == 1),
                  f"[CV2 exact-iff] {name} N={N}")
            if not exact:
                exact_fail += 1
        b_prev = b
    # CV2-T mantissa tracking from sampled hops
    tracking = []
    if check_tracking and n_hops >= 12:
        st2 = Corner(depths[0])
        states = [(st2.D, st2.H, st2.C)]
        for N in range(1, n_hops + 1):
            st2.step(depths[N])
            states.append((st2.D, st2.H, st2.C))
        for N0 in (2, n_hops // 3, n_hops // 2):
            D0, H0, C0 = states[N0]
            b0 = b_of(D0, H0, C0)
            hops_left = n_hops - N0
            if b0 % 2 == 1:
                dtail, gtail, mtail = orbit_word(b0, depths[N0], hops_left)
                agree = 0
                for k in range(1, hops_left + 1):
                    Dk, Hk, Ck = states[N0 + k]
                    bk = b_of(Dk, Hk, Ck)
                    if (gtail[k - 1] == 1 and dtail[k] == depths[N0 + k]
                            and mtail[k] == bk):
                        agree += 1
                    else:
                        break
            else:
                agree = 0  # an even b0 is no mantissa; EXACT fails at once
            # first EXACT failure after N0, recomputed along the word
            kfail = None
            bprev = b0
            for k in range(1, hops_left + 1):
                Dk, Hk, Ck = states[N0 + k]
                num0 = 3 ** depths[N0 + k - 1] * bprev + 1
                if v2(num0) != 1 + depths[N0 + k]:
                    kfail = k
                    break
                bprev = b_of(Dk, Hk, Ck)
            expect = hops_left if kfail is None else kfail - 1
            check(agree == expect,
                  f"[CV2-T] {name} N0={N0} agree={agree} expect={expect}")
            tracking.append({"N0": N0, "agree": agree,
                             "first_exact_fail": kfail})
    res = {"hops": n_hops, "even_b_density": round(even_b / max(n_hops, 1), 4),
           "exact_fail_density": round(exact_fail / max(n_hops - 1, 1), 4),
           "t_zero": t_zero, "t_pos": t_pos, "low": low, "high": high,
           "final_rbar_bits": prev_rbar.bit_length() if prev_rbar else 0,
           "final_H": prev_H, "tracking": tracking}
    print(f"WORD {name}: hops={n_hops} even_b={res['even_b_density']} "
          f"exact_fail={res['exact_fail_density']} low/high={low}/{high} "
          f"t0/t+={t_zero}/{t_pos} rbar_bits={res['final_rbar_bits']} "
          f"H={prev_H}")
    return res


# ---- adversaries ---------------------------------------------------------

def macro_adversary_run(objective: str, n_blocks: int):
    """Choose each next block adaptively; word = concatenation of blocks'
    depth runs (all start with depth 1, so evaluation is exact)."""
    depths = list(P_DEPTHS)  # first block fixed = P
    choices = ["P"]
    for _ in range(n_blocks - 1):
        scores = {}
        for cand, cdep in (("P", P_DEPTHS), ("Q", Q_DEPTHS)):
            trial = depths + list(cdep)
            # evaluate the candidate's 9 new hops; the hop consuming
            # d_{N+1} of the NEXT block uses depth 1 = both blocks' first
            st = Corner(trial[0])
            for N in range(1, len(depths)):
                st.step(trial[N])
            evens = 0
            last_rbar = None
            for N in range(len(depths), len(trial)):
                st.step(trial[N])
                b = b_of(st.D, st.H, st.C)
                if b % 2 == 0:
                    evens += 1
                last_rbar = rbar_of(st.D, st.H, st.C)
            scores[cand] = {"evens": evens, "rbar": last_rbar}
        if objective == "min_rbar":
            pick = "P" if scores["P"]["rbar"] <= scores["Q"]["rbar"] else "Q"
        elif objective == "max_rbar":
            pick = "P" if scores["P"]["rbar"] >= scores["Q"]["rbar"] else "Q"
        elif objective == "dodge_parity":
            pick = "P" if scores["P"]["evens"] <= scores["Q"]["evens"] else "Q"
        else:  # force_even
            pick = "P" if scores["P"]["evens"] >= scores["Q"]["evens"] else "Q"
        choices.append(pick)
        depths += list(P_DEPTHS if pick == "P" else Q_DEPTHS)
    return depths, choices


def letter_adversary_run(objective: str, n_hops: int):
    """Depth-per-hop adversary with a STRICT NT-margin guard: whenever the
    running margin D*log2(3) - H falls under 0.04*N + 1 (the {P,Q} family's
    drift rate plus slack), the choice is overridden to depth 2 (the only
    margin-building move; d=1 loses ~0.4 bits/hop and, unguarded, the
    adversary collapses onto the trivial cycle's periodic word — observed).
    The resulting words are NT-drifting but NOT certified members of the
    filed corner family; the macro adversary is the bar-honest class
    stress, this one probes the wider gap-one depth-{1,2} NT grammar."""
    import math
    LOG3 = math.log2(3)
    st = Corner(1)
    depths = [1]
    forced = 0
    for N in range(1, n_hops + 1):
        margin_low = (st.D + st.d[-1]) * LOG3 - (st.H + 2) < 0.04 * N + 1
        if margin_low:
            forced += 1
            pick_x = 2
        else:
            cands = []
            for x in (1, 2):
                Dp, Hp, Cp = st.peek(x)
                b = b_of(Dp, Hp, Cp)
                r = rbar_of(Dp, Hp, Cp)
                cands.append((x, b, r))
            if objective == "dodge_parity":
                odd = [c for c in cands if c[1] % 2 == 1]
                pick_x = odd[0][0] if odd else cands[0][0]
            else:  # min_rbar
                pick_x = min(cands, key=lambda c: c[2])[0]
        st.step(pick_x)
        depths.append(pick_x)
    return depths, forced


# ---- planted realizable controls ----------------------------------------

def find_planted(limit: int, want: int):
    """Odd m0 whose true orbit stays in the gap-one depth-{1,2} grammar
    longest (searched, top `want`)."""
    best = []
    for m0 in range(1, limit, 2):
        for d0 in (1, 2):
            x = (1 << d0) * m0 - 1
            hops = 0
            cur = x
            while True:
                dep = v2(cur + 1)
                if hops > 0 and dep not in (1, 2):
                    break
                y = 3 ** dep * (cur + 1) // (1 << dep) - 1
                gap = v2(y)
                if gap != 1:
                    break
                cur = y >> 1
                hops += 1
                if hops > 60:
                    break
            best.append((hops, m0, d0))
    best.sort(reverse=True)
    return best[:want]


# ==== run =================================================================

word_reports = {}

# named controls
named = named_corner_words(46)
for name, (dw, gw) in named.items():
    assert all(x == 1 for x in gw)
    word_reports[name] = run_word(name, dw[:406])

# constant word + closed form b_N = P_N - 1
const_d = [2] * 200
word_reports["constant_d2"] = run_word("constant_d2", const_d,
                                       check_tracking=False)
stc = Corner(2)
for N in range(1, 200):
    stc.step(2)
    check(b_of(stc.D, stc.H, stc.C) == 3 ** stc.D - 1,
          f"[CV4 const closed form] N={N}")
print("CV4 PASS constant word: b_N = 3^{D_N} - 1 (even) at 199 hops — the "
      "twin-realized periodic control fires the parity criterion, correctly")

# macro adversaries (the bar-honest adaptive stress)
adv_results = {}
for obj in ("min_rbar", "max_rbar", "dodge_parity", "force_even"):
    depths, choices = macro_adversary_run(obj, 45)
    r = run_word(f"macro_{obj}", depths)
    r["blocks"] = "".join(choices)
    adv_results[f"macro_{obj}"] = r

# letter adversaries (NT-guarded)
for obj in ("dodge_parity", "min_rbar"):
    depths, forced = letter_adversary_run(obj, 300)
    r = run_word(f"letter_{obj}", depths, check_tracking=False)
    r["guard_forced"] = forced
    adv_results[f"letter_{obj}"] = r

# planted realizable
planted = find_planted(400000, 4)
planted_results = []
for hops, m0, d0 in planted:
    dw, gw, mw = orbit_word(m0, d0, hops)
    assert all(x == 1 for x in gw)
    st = Corner(d0)
    S = Fraction(0)
    onset = None
    for N in range(1, hops + 1):
        Dp, Hp, Cp = st.peek(dw[N])
        S += Fraction(1 << st.H, 3 ** Dp)
        st.step(dw[N])
        D, H, C = st.D, st.H, st.C
        P, Q = 3 ** D, 1 << H
        b = b_of(D, H, C)
        low = (P * rbar_of(D, H, C) + C) // Q < P
        past_onset = m0 * P + C < Q * P
        if past_onset and onset is None:
            onset = N
        if past_onset:
            check(b == mw[N] and b % 2 == 1,
                  f"[CV4 necessity] m0={m0} N={N}")
        if Q > m0:
            check(rbar_of(D, H, C) == m0, f"[planted rbar=m0] m0={m0} N={N}")
        if b % 2 == 0:
            check(m0 * P + C >= Q * P,
                  f"[CV4 certificate] m0={m0} N={N}")
    planted_results.append({"m0": m0, "d0": d0, "hops": hops,
                            "onset": onset})
    print(f"PLANTED m0={m0} d0={d0}: {hops} in-grammar hops, onset={onset} "
          f"— b_N = m_N odd past onset, rbar = m0 past 2^H > m0, every "
          f"even-b index certified")

report["words"] = word_reports
report["adversaries"] = adv_results
report["planted"] = planted_results
report["fails"] = fails

OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(report, indent=2) + "\n")
if fails:
    print(f"RESULT FAIL ({len(fails)} failures)")
    sys.exit(1)
print("RESULT ALL PASS r3 criterion + adaptive stress (C3, CV1, CV2, CV4)")
