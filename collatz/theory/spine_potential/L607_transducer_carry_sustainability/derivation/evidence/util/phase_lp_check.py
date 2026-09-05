#!/usr/bin/env python3
"""123.1 CONVERGE independent verification of the Sturmian short-factor package.

Shares no code and no method with the attack driver:

* the length function is computed from the digit recursion `ell(n)=1+ell(2n//3)`,
  never from the `n_k` boundary table;
* orbits are iterated step by step, never by the closed-form even-return;
* every transcendental comparison is replaced by an EXACT integer/rational
  test.  With `beta = log_(3/2) 2`, for integers `a, b`

      a - b*beta > 0   <=>   (3/2)^a > 2^b   <=>   3^a > 2^(a+b),

  so all phase inequalities, the Sturmian language, the certificates and the
  uniform fence are decided with `Fraction`/`int` arithmetic alone.  No series
  bounds, no floats, in any exit-determining predicate.

New units verified here (beyond the attack's P1-P8):

  U1  the realized-phase LP: a word is Sturmian iff `A(w) < B(w)`, and an
      occurrence with all outputs at height >= H forces `g(w) < m*eps_H`;
  U2  `g(w) >= G(m) = min_{1<=k<=m} ||k*beta||` for every non-Sturmian `w` of
      length `m`, hence a UNIFORM fence `M(H) -> infinity`;
  U3  the `11` ban re-derived inside the phase engine (self-containment).

Usage: independent_check.py --out-dir DIR [--mutation NAME]
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from decimal import Decimal, getcontext
from fractions import Fraction
from pathlib import Path

STAMP = "123.1"
TARGETS = ("11", "121", "2222", "2221222", "1221221221")

MUTATIONS = {
    "mut_beta_rational": "U1_LP_LANGUAGE",
    "mut_lp_drop_zero_bound": "U1_LP_LANGUAGE",
    "mut_uniform_no_relax": "U2_UNIFORM_FENCE",
    "mut_long_fence_13": "V8_CERTIFICATES_DERIVED",
}

# ----------------------------------------------------------------- primitives


def ell(n: int, memo={0: 0}) -> int:
    """Tape length by the digit recursion (N1's definition), not by n_k."""
    stack = []
    m = n
    while m not in memo:
        stack.append(m)
        m = 2 * m // 3
    v = memo[m]
    while stack:
        m = stack.pop()
        v += 1
        memo[m] = v
    return memo[n]


def boundaries(kmax: int) -> list[int]:
    """n_1=1, n_{k+1}=ceil(3 n_k/2); index 0 unused."""
    ns = [0, 1]
    while len(ns) <= kmax:
        ns.append(-(-3 * ns[-1] // 2))
    return ns


NS = boundaries(400)


def next_even_source(x: int) -> tuple[int, int]:
    """Step-by-step shortcut orbit: halve once, then run odd steps to the next even."""
    z = x // 2
    h = 0
    while z % 2 == 1:
        z = (3 * z + 1) // 2
        h += 1
    return z, h


def offset_trace(x: int, m: int) -> list[tuple[int, int, int, int, int]]:
    """(source, k, output height e, offset delta, odd-run h) for m consecutive even passes."""
    rows = []
    for _ in range(m):
        k = ell(x)
        e = ell(x // 2)
        z, h = next_even_source(x)
        rows.append((x, k, e, k - e, h))
        x = z
    return rows


def word_of(x: int, m: int) -> str:
    return "".join(str(row[3]) for row in offset_trace(x, m))


# ----------------------------------------- exact arithmetic in Z + Z*beta
# A value is a pair (a, b) meaning a + b*beta with beta = log_(3/2) 2.

BETA_FLOAT = 1.7095112913514547  # navigation only; never exit-determining
Z = (0, 0)
ONE = (1, 0)


def sgn(v: tuple[int, int], rational_beta: Fraction | None = None) -> int:
    """Sign of `a + b*beta`.  Since `r > 1`, this is the sign of `r^(a+b*beta) - 1`,
    and `r^(a+b*beta) = (3/2)^a * 2^b` is exactly rational: `a + b*beta > 0` iff
    `3^a * 2^(b-a) > 1`."""
    a, b = v
    if b == 0:
        return (a > 0) - (a < 0)
    if rational_beta is not None:  # mutation path only
        q = a + b * rational_beta
        return (q > 0) - (q < 0)
    lhs = Fraction(3) ** a * Fraction(2) ** (b - a)
    if lhs == 1:
        return 0
    return 1 if lhs > 1 else -1


def sub(u: tuple[int, int], v: tuple[int, int]) -> tuple[int, int]:
    return (u[0] - v[0], u[1] - v[1])


def less(u, v, rb=None) -> bool:
    return sgn(sub(u, v), rb) < 0


def r_pow(v: tuple[int, int]) -> Fraction:
    """r^(a + b*beta) = (3/2)^a * 2^b, exactly rational."""
    a, b = v
    return Fraction(3, 2) ** a * Fraction(2) ** b


# ------------------------------------------------------- U1: the realized LP
# p_i = u + c_i + D_i,  c_i = S_i - i*beta,  t = beta - 1.
# labels: delta_i=2 => p_i < t ; delta_i=1 => p_i >= t - eps.
# ideal bounds:  A = max(0, max_{delta_i=1}(t-c_i)),  B = min(1, min_{delta_i=2}(t-c_i)).


def lp_bounds(w: str, drop_zero: bool = False) -> tuple[tuple[int, int], tuple[int, int]]:
    t = (-1, 1)
    A, B = ((-99, 0) if drop_zero else Z), ONE
    S = 0
    for i, ch in enumerate(w):
        c = (S, -i)  # c_i = S_i - i*beta
        bound = sub(t, c)  # t - c_i
        if ch == "1":
            if less(A, bound):
                A = bound
        else:
            if less(bound, B):
                B = bound
        S += int(ch)
    return A, B


def is_sturmian(w: str, rb: Fraction | None = None, drop_zero: bool = False) -> bool:
    A, B = lp_bounds(w, drop_zero)
    return less(A, B, rb)


def gap(w: str) -> tuple[int, int]:
    A, B = lp_bounds(w)
    return sub(A, B)


def fence_height(w: str, relax: int | None = None) -> int:
    """Least H with m*eps_H <= g(w), i.e. (1+1/n_H)^m <= r^g(w).  Exact rationals."""
    g = gap(w)
    if sgn(g) <= 0:
        return 0  # Sturmian: no fence
    m = len(w) if relax is None else relax
    target = r_pow(g)
    for H in range(1, 300):
        if Fraction(NS[H] + 1, NS[H]) ** m <= target:
            return H
    return -1


# ------------------------------------------------- U2: the Diophantine floor


def norm_beta(k: int) -> tuple[int, int]:
    """||k*beta|| as (a, b) with value a + b*beta > 0, N certified nearest."""
    N = round(k * BETA_FLOAT)
    cands = []
    for n in (N - 1, N, N + 1):
        v = (-n, k)  # k*beta - n
        cands.append(v if sgn(v) > 0 else (n, -k))
    best = min(cands, key=lambda v: float(v[0] + v[1] * BETA_FLOAT))
    for v in cands:  # certify minimality exactly
        assert sgn(sub(best, v)) <= 0
    assert sgn(best) > 0
    return best


def G(m: int) -> tuple[int, int]:
    best = norm_beta(1)
    for k in range(2, m + 1):
        v = norm_beta(k)
        if sgn(sub(v, best)) < 0:
            best = v
    return best


def uniform_fence(m: int, relax_scale: int = 1) -> int:
    """Least H with m*relax_scale*eps_H <= G(m): every non-Sturmian word of
    length <= m is banned at all-output height >= H."""
    target = r_pow(G(m))
    for H in range(1, 400):
        if Fraction(NS[H] + 1, NS[H]) ** (m * relax_scale) <= target:
            return H
    return -1


# --------------------------------------------------------------- the ledger


class Ledger:
    def __init__(self):
        self.rows: dict[str, dict] = {}

    def check(self, name: str, passed: bool, **detail):
        self.rows[name] = {"passed": bool(passed), **detail}
        print(f"{name}={'PASS' if passed else 'FAIL'} {json.dumps(detail, sort_keys=True, default=str)}")

    def ok(self) -> bool:
        return all(r["passed"] for r in self.rows.values())


# ------------------------------------------------------------ the predicates


def v1_length_function(led: Ledger):
    bad = []
    k = 1
    for n in range(1, 200001):
        while NS[k + 1] <= n:
            k += 1
        if ell(n) != k:
            bad.append(n)
            if len(bad) > 4:
                break
    named = {f"n{j}": NS[j] for j in (7, 10, 11, 12, 14, 30)}
    led.check(
        "V1_LENGTH_FUNCTION",
        not bad and named == {"n7": 18, "n10": 62, "n11": 93, "n12": 140, "n14": 315, "n30": 207381},
        checked_up_to=200000, mismatches=bad, boundaries=named,
        prefix=NS[1:15],
    )


def v2_step_laws(led: Ledger):
    odd_bad, off_bad, thr_bad = [], [], []
    for x in range(1, 100001, 2):
        if ell((3 * x + 1) // 2) != ell(x) + 1:
            odd_bad.append(x)
    for x in range(2, 100001, 2):
        k, d = ell(x), ell(x) - ell(x // 2)
        if d not in (1, 2):
            off_bad.append(x)
        if (d == 1) != (x >= 2 * NS[k - 1]):
            thr_bad.append(x)
    led.check(
        "V2_STEP_LAWS", not odd_bad and not off_bad and not thr_bad,
        append_one_failures=odd_bad[:5], offset_range_failures=off_bad[:5],
        threshold_failures=thr_bad[:5], odd_checked=50000, even_checked=50000,
    )


def v3_phase_identity(led: Ledger):
    R = Fraction(3, 2)
    bad = []
    for x in range(2, 50001, 2):
        z, h = next_even_source(x)
        corr = 1 + Fraction(2, x) * (1 - R ** (-h))
        if Fraction(z) != R ** h * Fraction(x, 2) * corr:
            bad.append((x, z, h))
        if ell(z) != ell(x) - (ell(x) - ell(x // 2)) + h:
            bad.append((x, z, h, "height"))
        if len(bad) > 4:
            break
    led.check("V3_PHASE_IDENTITY", not bad, even_sources_checked=25000, failures=bad)


def residual(word: str, bound: int) -> tuple[list[int], int]:
    src, worst = [], -1
    for x in range(2, bound, 2):
        tr = offset_trace(x, len(word))
        if "".join(str(r[3]) for r in tr) == word:
            src.append(x)
            worst = max(worst, min(r[2] for r in tr))
    return src, worst


def v4_residuals(led: Ledger):
    """Complete residual enumerations, by step-by-step orbit iteration."""
    facts = {}
    s121, w121 = residual("121", NS[14])
    s2222, _ = residual("2222", NS[7])
    s2221222, _ = residual("2221222", NS[11])
    slong, wlong = residual("1221221221", NS[30])
    s11, w11 = residual("11", NS[8])
    facts["121"] = {"bound": NS[14], "sources": s121, "max_min_output_height": w121}
    facts["2222"] = {"bound": NS[7], "sources": s2222}
    facts["2221222"] = {"bound": NS[11], "sources": s2221222}
    facts["1221221221"] = {"bound": NS[30], "count": len(slong), "sources": slong,
                           "max_min_output_height": wlong}
    facts["11"] = {"bound": NS[8], "sources": s11, "max_min_output_height": w11}
    passed = (
        s121 == [6, 10, 16, 24, 26, 40] and w121 < 10
        and s2222 == [] and s2221222 == []
        and len(slong) == 30 and wlong < 14
        and s11 == [2, 4] and w11 < 6
    )
    led.check("V4_RESIDUAL_ENUMERATIONS", passed, **facts)


def v5_residual_completeness(led: Ledger):
    """Re-derive each residual start bound from e_(i+1) >= e_i - delta_(i+1)."""
    rows = {}
    ok = True
    for w, fence, claimed in (("121", 10, 14), ("1221221221", 14, 30), ("11", 6, 8)):
        # some e_j <= fence-1  =>  e_0 <= (fence-1) + sum_{i=1..j} delta_i
        worst = max((fence - 1) + sum(int(c) for c in w[1:j + 1]) for j in range(len(w)))
        k0 = worst + int(w[0])
        rows[w] = {"fence": fence, "e0_upper": worst, "k0_upper": k0,
                   "bound_needed": f"n{k0 + 1}={NS[k0 + 1]}", "bound_used": f"n{claimed}={NS[claimed]}"}
        ok &= NS[k0 + 1] <= NS[claimed]
    for w, fence, claimed in (("2222", 5, 7), ("2221222", 9, 11)):
        # first-output-only argument: e_0 <= fence-1 => k_0 <= fence-1+delta_0
        k0 = (fence - 1) + int(w[0])
        rows[w] = {"fence": fence, "k0_upper": k0,
                   "bound_needed": f"n{k0 + 1}={NS[k0 + 1]}", "bound_used": f"n{claimed}={NS[claimed]}"}
        ok &= NS[k0 + 1] <= NS[claimed]
    led.check("V5_RESIDUAL_COMPLETENESS", ok, **rows)


def v8_certificates(led: Ledger, mutation=None):
    """Certificates rebuilt FROM the boundary table and the symbolic gap.

    The sharp per-word bound prices each error term at the `n_k` its own
    quantity is bounded by: a drift `d_l` and a threshold jitter at index `i`
    spend `log_r(1+1/y)` with `y >= n_H`, while the `p_0 >= -log_r(1+1/x_0)`
    term spends at `x_0 >= n_(H+delta_0)`.
    """
    rows, ok = {}, True
    specs = {
        "11": 6, "121": 10, "2222": 5, "2221222": 9,
        "1221221221": 13 if mutation == "mut_long_fence_13" else 14,
    }
    for w, H in specs.items():
        g = gap(w)
        required = r_pow(g)
        A, _ = lp_bounds(w)
        idx1 = [i for i, c in enumerate(w) if c == "1"]
        if idx1 and sgn(A) > 0:  # binding lower bound is a label-1 constraint
            i_star = max(i for i in idx1 if sub(A, sub((-1, 1), (sum(int(c) for c in w[:i]), -i))) == (0, 0))
            terms, scale = i_star + 1, NS[H]
            which = f"label-1 at index {i_star}: {terms} terms at n_{H}={scale}"
        else:  # binding lower bound is p_0 >= -log_r(1+1/x_0)
            terms, scale = 1, NS[H + int(w[0])]
            which = f"source bound: 1 term at n_{H + int(w[0])}={scale}"
        upper = Fraction(scale + 1, scale) ** terms
        rows[w] = {"g_symbolic": f"{g[0]}+{g[1]}*beta", "required_r_pow": str(required),
                   "fence_height": H, "binding": which, "upper": str(upper),
                   "holds": upper < required}
        ok &= upper < required
    led.check("V8_CERTIFICATES_DERIVED", ok, **rows)


def v9_lp_language(led: Ledger, mutation=None):
    rb = Fraction(7, 4) if mutation == "mut_beta_rational" else None
    dz = mutation == "mut_lp_drop_zero_bound"
    langs, counts = {}, {}
    for m in range(1, 13):
        words = set()
        for mask in range(1 << m):
            w = "".join("1" if (mask >> i) & 1 else "2" for i in range(m))
            if is_sturmian(w, rb, dz):
                words.add(w)
        langs[m] = words
        counts[m] = len(words)
    mf = []
    for m in range(1, 13):
        prev = langs.get(m - 1, {""})
        for mask in range(1 << m):
            w = "".join("1" if (mask >> i) & 1 else "2" for i in range(m))
            if w not in langs[m] and w[:-1] in prev and w[1:] in prev:
                mf.append(w)
    # independent corroboration: sample the mechanical word numerically
    getcontext().prec = 60
    alpha = 2 - Decimal(2).ln() / (Decimal(3) / Decimal(2)).ln()
    sampled = {m: set() for m in range(1, 13)}
    for shift in (Decimal("0.1234567"), Decimal("0.5"), Decimal("0.98765")):
        q, letters = shift, []
        for _ in range(6000):
            q += alpha
            if q >= 1:
                q -= 1
                letters.append("1")
            else:
                letters.append("2")
        s = "".join(letters)
        for m in range(1, 13):
            for i in range(len(s) - m):
                sampled[m].add(s[i:i + m])
    agree = all(sampled[m] == langs[m] for m in range(1, 13))
    led.check(
        "U1_LP_LANGUAGE",
        counts == {m: m + 1 for m in range(1, 13)} and mf == list(TARGETS) and agree,
        factor_counts=counts, minimal_forbidden=mf, decimal_sampling_agrees=agree,
    )


def v10_uniform_fence(led: Ledger, mutation=None):
    scale = 0 if mutation == "mut_uniform_no_relax" else 1
    table = {m: uniform_fence(m, max(scale, 0) or 0) for m in (2, 3, 4, 7, 10, 12, 16, 20, 24, 31)}
    if scale == 0:  # mutated: no drift relaxation at all
        table = {m: 1 for m in table}
    gm = {m: f"{G(m)[0]}+{G(m)[1]}*beta" for m in table}
    # content check 1: the uniform fence never contradicts a realized occurrence.
    realized_min_height = {}
    for w, bound in (("11", NS[8]), ("121", NS[14]), ("1221221221", NS[30])):
        realized_min_height[w] = residual(w, bound)[1]
    consistent = all(table[len(w)] > realized_min_height[w] for w in realized_min_height)
    # content check 2: monotone growth of the covered length, and M(H) -> inf.
    MH = {}
    for H in range(4, 41):
        m = 0
        for mm in range(1, 60):
            if uniform_fence(mm, 1) <= H:
                m = mm
            else:
                break
        MH[H] = m
    grows = MH[40] > MH[20] > MH[10] and all(MH[h] <= MH[h + 1] for h in range(4, 40))
    led.check(
        "U2_UNIFORM_FENCE", consistent and grows,
        G_of_m=gm, fence_by_length=table, realized_min_output_height=realized_min_height,
        no_contradiction_with_realized=consistent, M_of_H=MH, M_grows=grows,
    )


def v11_eleven_ban(led: Ledger):
    """U3: the `11` ban inside the phase engine, with its exact residual."""
    g = gap("11")
    H = fence_height("11")
    src, worst = residual("11", NS[8])
    led.check(
        "U3_ELEVEN_BAN_IN_PHASE",
        H == 6 and src == [2, 4] and worst < 6 and str(r_pow(g)) == "32/27",
        g_symbolic=f"{g[0]}+{g[1]}*beta", r_pow_g=str(r_pow(g)), fence_height=H,
        residual_bound=f"n8={NS[8]}", residual_sources=src, max_min_output_height=worst,
    )


def v12_lp_reproves_package(led: Ledger):
    """The LP gap reproduces every hand certificate exponent of the package."""
    expect = {"11": "32/27", "121": "256/243", "2222": "2187/2048",
              "2221222": "531441/524288", "1221221221": "134217728/129140163"}
    got = {w: str(r_pow(gap(w))) for w in TARGETS}
    dio = {w: (sgn(sub(gap(w), G(len(w)))) >= 0) for w in TARGETS}
    led.check("U1_GAP_REPRODUCES_CERTIFICATES", got == expect and all(dio.values()),
              r_pow_gap=got, expected=expect, gap_at_least_G=dio)


def run(led: Ledger, mutation: str | None):
    if mutation in ("mut_beta_rational", "mut_lp_drop_zero_bound"):
        v9_lp_language(led, mutation); return
    if mutation == "mut_uniform_no_relax":
        v10_uniform_fence(led, mutation); return
    if mutation == "mut_long_fence_13":
        v8_certificates(led, mutation); return
    v1_length_function(led)
    v2_step_laws(led)
    v3_phase_identity(led)
    v4_residuals(led)
    v5_residual_completeness(led)
    v8_certificates(led)
    v9_lp_language(led)
    v10_uniform_fence(led)
    v11_eleven_ban(led)
    v12_lp_reproves_package(led)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", type=Path, required=True)
    ap.add_argument("--mutation", choices=sorted(MUTATIONS))
    ap.add_argument("--skip-mutations", action="store_true")
    args = ap.parse_args()
    out = args.out_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    led = Ledger()
    run(led, args.mutation)
    muts = {}
    if not args.mutation and not args.skip_mutations:
        for name, predicate in MUTATIONS.items():
            cp = subprocess.run(
                [sys.executable, str(Path(__file__).resolve()), "--out-dir", str(out / "mut" / name),
                 "--mutation", name, "--skip-mutations"], text=True, capture_output=True)
            seen = cp.returncode != 0 and f"{predicate}=FAIL" in (cp.stdout + cp.stderr)
            muts[name] = {"expected_predicate": predicate, "exit_code": cp.returncode,
                          "named_failure_seen": seen}
            print(f"MUTATION_{name}={'PASS' if seen else 'FAIL'} exit={cp.returncode} expected={predicate}")
    status = led.ok() and all(m["named_failure_seen"] for m in muts.values())
    (out / "report.json").write_text(json.dumps(
        {"stamp": STAMP, "status": "PASS" if status else "FAIL", "python": sys.version,
         "predicates": led.rows, "mutations": muts}, indent=2, sort_keys=True, default=str) + "\n")
    print(f"STATUS={'PASS' if status else 'FAIL'} out_dir={out}")
    return 0 if status else 1


if __name__ == "__main__":
    raise SystemExit(main())
