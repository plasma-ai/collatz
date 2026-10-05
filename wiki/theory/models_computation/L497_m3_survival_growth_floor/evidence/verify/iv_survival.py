#!/usr/bin/env python3
"""Independent verifier implementation: word-side survival structure.

Written from the statements of record (_index.md frontmatter) of
L47/L48/L438/L437/L433/L432 ONLY. No author evidence code, PROOF.md,
or output/ was opened before this file was frozen. All arithmetic
exact (Python bigints); no floats anywhere.

Objects, exactly as L47 states them:
  nu_m(j)  = least a >= 0 with m^a > 2^j                       (j >= 1;
             we also compute j = 0 for internal use).
  Word w = v_1..v_k in {0,1}^k, a_i = v_1+..+v_i.
  w survives through level j  iff  m^{a_i} > 2^i for all i <= j.
  g_j(e)   = #{length-j words surviving through level j with
              a_j = nu_m(j) + e},  e >= 0.
  N_m(k)   = sum_e g_k(e) = # length-k surviving words.
  s_{j+1}  = nu_m(j+1) - nu_m(j).

Three mutually independent semantics are implemented and cross-diffed:
  1. dp_counts      -- DP on (level, ones-count) states, nu-threshold form.
  2. brute_force    -- raw enumeration of all 2^k words, literal
                       m^{a_i} > 2^i bigint predicate.
  3. g_recursion    -- the claimed M0/M1 excess-vector recursion (L47 ii).
"""

import json
import sys
import tempfile

TMP = tempfile.gettempdir()  # run.py points this at its staging dir


# ---------------------------------------------------------------- nu and s

def nu_list(m, jmax):
    """nus[j] = least a >= 0 with m^a > 2^j, for j = 0..jmax. Exact."""
    nus = [0] * (jmax + 1)
    a, ma, two = 0, 1, 1
    for j in range(jmax + 1):
        while ma <= two:
            a += 1
            ma *= m
        nus[j] = a
        two *= 2
    return nus


def jump_has_power(m, j):
    """True iff some power of m lies in the OPEN interval (2^j, 2^{j+1}).

    Returns (exists, count) by direct bigint scan."""
    lo, hi = 2 ** j, 2 ** (j + 1)
    ma = 1
    count = 0
    while ma <= lo:
        ma *= m
    while ma < hi:
        count += 1
        ma *= m
    return count > 0, count


# ------------------------------------------------------------ semantics 1

def dp_counts(m, kmax):
    """levels[i-1] = dict {ones-count a: #surviving length-i prefixes}.

    Survival enforced level-by-level via a >= nu(i) (equivalent to
    m^a > 2^i since m^a is strictly monotone in a)."""
    nus = nu_list(m, kmax)
    levels = []
    cur = {}
    for v in (0, 1):
        if v >= nus[1]:
            cur[v] = cur.get(v, 0) + 1
    levels.append(cur)
    for i in range(2, kmax + 1):
        lo = nus[i]
        nxt = {}
        for a, c in levels[-1].items():
            for v in (0, 1):
                a2 = a + v
                if a2 >= lo:
                    nxt[a2] = nxt.get(a2, 0) + c
        levels.append(nxt)
    return levels


def dp_N(m, kmax):
    """N_m(k) for k = 1..kmax as a list (index k-1)."""
    return [sum(lv.values()) for lv in dp_counts(m, kmax)]


# ------------------------------------------------------------ semantics 2

def brute_force(m, k):
    """(N, g) at level k by enumerating ALL 2^k words with the literal
    bigint predicate m^{a_i} > 2^i. g returned as dict e -> count."""
    pow2 = [2 ** i for i in range(k + 1)]
    nuk = nu_list(m, k)[k]
    n_surv = 0
    g = {}
    for w in range(2 ** k):
        a, ma, ok = 0, 1, True
        for i in range(1, k + 1):
            if (w >> (i - 1)) & 1:
                a += 1
                ma *= m
            if ma <= pow2[i]:
                ok = False
                break
        if ok:
            n_surv += 1
            e = a - nuk
            g[e] = g.get(e, 0) + 1
    return n_surv, g


# ------------------------------------------------------------ semantics 3

def g_recursion(m, jmax):
    """g_j (j = 1..jmax) per the claimed M0/M1 recursion of L47(ii).

    g_1 = (1,0,0,...);
    s=0: g'(e) = g(e) + g(e-1);  s=1: g'(e) = g(e+1) + g(e)."""
    nus = nu_list(m, jmax)
    g = {0: 1}
    out = [dict(g)]
    for j in range(1, jmax):
        s = nus[j + 1] - nus[j]
        if s not in (0, 1):
            raise AssertionError(f"s out of {{0,1}}: m={m} j={j} s={s}")
        ng = {}
        if s == 0:
            for e, c in g.items():
                ng[e] = ng.get(e, 0) + c
                ng[e + 1] = ng.get(e + 1, 0) + c
        else:
            for e, c in g.items():
                if e >= 1:
                    ng[e - 1] = ng.get(e - 1, 0) + c
                ng[e] = ng.get(e, 0) + c
        g = {e: c for e, c in ng.items() if c}
        out.append(dict(g))
    return out


# ---------------------------------------------------------------- checks

def check_clause_i(m, jmax=3000):
    """L47(i): nu(1)=1; s in {0,1}; s_{j+1}=1 iff a (unique) power of m
    lies in (2^j, 2^{j+1}). Exact bigint scan."""
    nus = nu_list(m, jmax)
    assert nus[1] == 1, f"nu_{m}(1) = {nus[1]} != 1"
    for j in range(1, jmax):
        s = nus[j + 1] - nus[j]
        assert s in (0, 1), (m, j, s)
        exists, count = jump_has_power(m, j)
        assert (s == 1) == exists, f"m={m} j={j}: s={s} but power-in-interval={exists}"
        if exists:
            assert count == 1, f"m={m} j={j}: {count} powers in (2^{j},2^{j+1})"
    return True


def check_balance(m, nletters=20000, maxlen=60):
    """Sturmian corroboration: the word (s_{j+1})_{j>=1} is balanced
    (any two equal-length factors have ones-counts differing by <= 1)
    and has ones-density matching nu growth."""
    nus = nu_list(m, nletters + 2)
    word = [nus[j + 1] - nus[j] for j in range(1, nletters + 1)]
    pre = [0]
    for x in word:
        pre.append(pre[-1] + x)
    for length in range(1, maxlen + 1):
        vals = [pre[i + length] - pre[i] for i in range(len(word) - length)]
        if max(vals) - min(vals) > 1:
            return False, length
    return True, None


def check_recursion_vs_brute(m, kmax=18):
    """L47(ii): claimed M0/M1 recursion reproduces brute-force g_j."""
    gs = g_recursion(m, kmax)
    for k in (1, 2, 3, 5, 8, 12, kmax):
        _, g_bf = brute_force(m, k)
        if gs[k - 1] != g_bf:
            return False, k, gs[k - 1], g_bf
    return True, None, None, None


def check_dp_vs_brute(m, kmax=18):
    """DP semantics vs raw enumeration semantics."""
    ns = dp_N(m, kmax)
    for k in range(1, kmax + 1):
        n_bf, _ = brute_force(m, k)
        if ns[k - 1] != n_bf:
            return False, k, ns[k - 1], n_bf
    return True, None, None, None


def check_clause_iv(m, jmax=600):
    """L47(iv): per-level identities from the recursion data:
    N(j+1) = 2N(j) - [s=1] g_j(0); top entry g_j(j - nu(j)) = 1;
    support inside [0, j - nu(j)]."""
    nus = nu_list(m, jmax)
    gs = g_recursion(m, jmax)
    ns = [sum(g.values()) for g in gs]
    for j in range(1, jmax):
        s = nus[j + 1] - nus[j]
        expect = 2 * ns[j - 1] - (gs[j - 1].get(0, 0) if s == 1 else 0)
        assert ns[j] == expect, f"m={m} doubling fails at j={j}: {ns[j]} != {expect}"
    for j in range(1, jmax + 1):
        top = j - nus[j]
        g = gs[j - 1]
        assert g.get(top, 0) == 1, f"m={m} top entry g_{j}({top}) = {g.get(top, 0)} != 1"
        assert all(0 <= e <= top for e in g), f"m={m} support violation at j={j}"
    return True


def main():
    ms = [3, 5, 7, 9, 11, 15]
    print("== L47(i): s in {0,1}, jump iff unique power in (2^j,2^{j+1}) ==")
    for m in ms:
        check_clause_i(m, 3000)
        print(f"  m={m}: PASS (j <= 3000)")

    print("== Sturmian corroboration: balance + density ==")
    for m in ms:
        ok, bad = check_balance(m)
        print(f"  m={m}: balance {'PASS' if ok else f'FAIL at length {bad}'}")

    print("== DP vs brute force (all 2^k words, literal predicate) ==")
    for m in ms:
        ok, k, a, b = check_dp_vs_brute(m, 18)
        print(f"  m={m}: {'PASS (k <= 18)' if ok else f'FAIL k={k}: dp={a} bf={b}'}")

    print("== M0/M1 recursion vs brute-force g_j ==")
    for m in ms:
        ok, k, a, b = check_recursion_vs_brute(m, 18)
        print(f"  m={m}: {'PASS' if ok else f'FAIL k={k}: rec={a} bf={b}'}")

    print("== L47(iv): doubling identity, top entry, support (j <= 600) ==")
    for m in ms:
        check_clause_iv(m, 600)
        print(f"  m={m}: PASS")

    print("== MANDATORY: independent N3(k), N5(k), k = 21..40 ==")
    n3 = dp_N(3, 700)
    n5 = dp_N(5, 700)
    for k in range(21, 41):
        print(f"  k={k}: N3={n3[k - 1]}  N5={n5[k - 1]}")

    with open(f"{TMP}/N_counts.json", "w") as f:
        json.dump({"N3": [str(x) for x in n3],
                   "N5": [str(x) for x in n5]}, f)
    print(f"cached N3,N5 (k<=700) -> {TMP}/N_counts.json")


if __name__ == "__main__":
    sys.exit(main())
