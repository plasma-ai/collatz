#!/usr/bin/env python3
"""Independent second certificate for the occupancy--residue pincer.

Written from the derivation displays alone; shares no code with
`occupancy_pincer_check.py` or the cross-check legs beside it.
Standard library only; every decision is an exact
integer or Fraction comparison; no float enters any predicate.

Certifies (content predicates, all computed):
  R1  N22's exact rational comparison (197/100)^5 - 3125/108, digit-exact.
  R2  exact binomial tail enumeration vs (197/100)^s for s <= 60.
  R3  class recursion bounds r^(k-1) <= n_k <= 2 r^(k-1) - 1, s_k = ceil(n_k/2),
      for all k <= 5001 (exact big-int recursion).
  R4  certificates (C1)-(C5): cleared base cases at K=4000 (both parities for
      C2-C4), the four step-ratio inequalities, and direct checks at
      k in 4000..4011 and k = 5000.
  R5  the sign-site payment: 2s <= 3 L_k at sample k (so su <= 1/2), plus the
      direct content check (1 + 1/(3 L_k))^s <= SLACK (= 2) at k = 4000.
  R6  end-to-end pincer at ACTUAL constants: q^s (s_k/2^s + 1) + s L_k
      < s_k / k^2 at k in {4000, 4001, 4500, 5000}.
  R7  N23**'s head: certified upper bound for sum_{k<4000} 3 ceil(n_k/2)/n_k,
      plus tail 3/3999, total < 6001.
  R8  N24.1's exponent: (200/199)^81 > 3/2 AND (200/199)^80 < 3/2
      (81 is the MINIMAL exponent; eta > 1/81 strict).
  R9  terminal-cycle control: T(1) = 2, T(2) = 1 (value recurrence = the
      injectivity failure that fences the dip count).
  R10 N24's class-cover: m = 50 k' - 49(k-1) >= 200 on [4078, 4300] and
      3^200 > 2^300; L_k^50 <= 4^50 r^(49(k-1)) at spot k.
  R11 N24's four-piece closure at exact n_j: k in {4078, 4100, 4127, 4158,
      4200}, tiers truncated at k', induction tier by its closed form.
  R12 residue ceiling: exhaustive s <= 8, interval lengths <= 40: every class
      meets an interval <= L//2^s + 1 times, and some case EXCEEDS
      floor(L/2^s) (the +1 is compulsory).

Mutations (each rebuilds the full certificate from a mutated config and must
fail exactly its named predicate):
  entropy_rho_half    -> R2   (threshold 3s/5 -> s/2: the entropy gap dies)
  theta_one           -> R6   (L_k -> n_k: the dip capacity overwhelms)
  sign_slack_one      -> R5   (product slack 2 -> 1: the +1 is unpaid)
  residue_slack_zero  -> R12  (ceil -> floor: finite witness kills the count)
  lambda_nine_tenths  -> R11  (bootstrap rate below the no-dip cap)

Exit 0 iff STATUS=PASS (all predicates pass and all mutations fire).
Re-run:  python3 occupancy_pincer_recheck.py
"""

from fractions import Fraction as F
from math import comb
import sys

R = F(3, 2)
K0 = 4000
KMAX = 5001


# ---------------------------------------------------------------- helpers

def iroot(x, m):
    """floor(x ** (1/m)) by integer Newton iteration."""
    if x < 2:
        return x
    t = 1 << ((x.bit_length() + m - 1) // m + 1)
    while True:
        t2 = ((m - 1) * t + x // t ** (m - 1)) // m
        if t2 >= t:
            break
        t = t2
    while t ** m > x:
        t -= 1
    while (t + 1) ** m <= x:
        t += 1
    return t


def nth_root_ceil(x, m):
    """Least integer L with L**m >= x  (x >= 1)."""
    t = iroot(x, m)
    return t if t ** m == x else t + 1


def build_classes(kmax):
    """n_k, s_k by the exact recursion n_1 = 1, n_{k+1} = ceil(3 n_k / 2)."""
    n = [None, 1]
    for _ in range(1, kmax + 1):
        n.append((3 * n[-1] + 1) // 2)  # ceil(3m/2) = (3m+1)//2, m >= 1
    s = [None] + [n[k + 1] - n[k] for k in range(1, kmax + 1)]
    return n, s


def T_shortcut(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


_L_CACHE = {}


def L_of(n, k):
    if k not in _L_CACHE:
        _L_CACHE[k] = nth_root_ceil(n[k] ** 49, 50)
    return _L_CACHE[k]


_R5_POW_CACHE = {}


def r5_powers(n):
    """The two config-independent big powers of the k = 4000 payment check."""
    if not _R5_POW_CACHE:
        k = 4000
        sw = (k + 1) // 2
        Lk = L_of(n, k)
        _R5_POW_CACHE["num"] = (3 * Lk + 1) ** sw   # ((3L+1)/(3L))^s numerator
        _R5_POW_CACHE["den"] = (3 * Lk) ** sw
    return _R5_POW_CACHE["num"], _R5_POW_CACHE["den"]


# ------------------------------------------------------------- the checks

def check_R1(cfg):
    q5 = F(cfg["q_num"], cfg["q_den"]) ** 5
    b5 = F(5 ** 5, 3 ** 3 * 2 ** 2)
    diff = q5 - b5
    return diff == F(198650580439, 270000000000) and diff > 0


def check_R2(cfg):
    q = F(cfg["q_num"], cfg["q_den"])
    num, den = cfg["rho_num"], cfg["rho_den"]  # threshold rho = num/den
    for s in range(1, 61):
        tail = sum(comb(s, j) for j in range(s + 1) if j * den >= num * s)
        if tail > q ** s:
            return False
    return True


def check_R3(n, s):
    p3, p2 = 1, 1  # 3^(k-1), 2^(k-1) held incrementally
    for k in range(1, KMAX + 1):
        if not (p3 <= n[k] * p2 and n[k] * p2 <= 2 * p3 - p2):
            return False  # r^(k-1) <= n_k <= 2 r^(k-1) - 1
        if s[k] != (n[k] + 1) // 2:
            return False  # s_k = ceil(n_k / 2)
        p3 *= 3
        p2 *= 2
    return True


def c1(k):  # (2k)^50 <= 3^50 r^(49(k-1))
    return (2 * k) ** 50 * 2 ** (49 * (k - 1)) <= 3 ** 50 * 3 ** (49 * (k - 1))


def c2(k):  # 2^(50s + k - 1) > 2^101 3^(k - 1 + 30 s)
    sk = (k + 1) // 2
    return 2 ** (50 * sk + k - 1) > 2 ** 101 * 3 ** (k - 1 + 30 * sk)


def c3(k):  # 4 k^2 197^s < 200^s
    sk = (k + 1) // 2
    return 4 * k * k * 197 ** sk < 200 ** sk


def c4(k):  # 8 k^2 197^s 2^(k-1) < 100^s 3^(k-1)
    sk = (k + 1) // 2
    return 8 * k * k * 197 ** sk * 2 ** (k - 1) < 100 ** sk * 3 ** (k - 1)


def c5(k):  # (16 k^3)^50 2^(k-1) < 3^(k-1)
    return (16 * k ** 3) ** 50 * 2 ** (k - 1) < 3 ** (k - 1)


def check_R4(cfg):
    K = cfg["K"]
    base = (c1(K) and c5(K)
            and c2(K) and c2(K + 1)
            and c3(K) and c3(K + 1)
            and c4(K) and c4(K + 1))
    # step ratios, cleared: r^49 (K/(K+1))^50 > 1 ; 2^52 > 3^32 ;
    # (197/200)((K+2)/K)^2 < 1 ; (197/225)((K+2)/K)^2 < 1 ;
    # r (K/(K+1))^150 > 1 ; monotone directions are elementary.
    steps = (3 ** 49 * K ** 50 > 2 ** 49 * (K + 1) ** 50
             and 2 ** 52 > 3 ** 32
             and 197 * (K + 2) ** 2 < 200 * K ** 2
             and 197 * (K + 2) ** 2 < 225 * K ** 2
             and 3 * K ** 150 > 2 * (K + 1) ** 150)
    direct = all(c1(k) and c2(k) and c3(k) and c4(k) and c5(k)
                 for k in list(range(4000, 4012)) + [5000])
    return base and steps and direct


def check_R5(cfg, n):
    slack = cfg["slack"]
    for k in [4000, 4001, 4500, 5000]:
        sw = (k + 1) // 2
        if not 2 * sw <= 3 * L_of(n, k):  # su <= 1/2
            return False
    num, den = r5_powers(n)  # (1+u)^s vs slack at k = 4000
    return num <= slack * den


def check_R6(cfg, n, s):
    q = F(cfg["q_num"], cfg["q_den"])
    for k in [4000, 4001, 4500, 5000]:
        sk_len = s[k]
        sw = (k + 1) // 2
        Lk = n[k] if cfg["theta_is_one"] else L_of(n, k)
        lhs = q ** sw * (F(sk_len, 2 ** sw) + 1) + sw * Lk
        if not lhs < F(sk_len, k * k):
            return False
    return True


def head_upper_scaled(n, s):
    SCALE = 10 ** 6
    up = sum((3 * s[k] * SCALE) // n[k] + 1 for k in range(1, K0))
    return F(up, SCALE)


def check_R7(n, s, verbose=True):
    head_up = head_upper_scaled(n, s)
    total = head_up + F(3, K0 - 1)  # tail sum_{k>=4000} 3/k^2 < 3/3999
    if verbose:
        print(f"  R7 head upper bound = {float(head_up):.6f}  (+ tail 3/3999)")
    return total < 6001


def check_R8():
    hi = 2 * 200 ** 81 > 3 * 199 ** 81   # (200/199)^81 > 3/2
    lo = 2 * 200 ** 80 < 3 * 199 ** 80   # (200/199)^80 < 3/2
    return hi and lo


def check_R9():
    return T_shortcut(1) == 2 and T_shortcut(2) == 1


def kprime(k):
    return -((-49 * (k - 1)) // 50) + 4  # ceil(49(k-1)/50) + 4


def check_R10(n):
    for k in range(4078, 4301):
        if 50 * kprime(k) - 49 * (k - 1) < 200:
            return False
    if not 3 ** 200 > 2 ** 300:
        return False
    for k in [4078, 4100, 4158, 4200]:
        Lk = L_of(n, k)
        # L_k^50 <= 4^50 r^(49(k-1))  cleared over 2^(49(k-1))
        if not Lk ** 50 * 2 ** (49 * (k - 1)) <= 4 ** 50 * 3 ** (49 * (k - 1)):
            return False
    return True


def check_R11(cfg, n, s):
    lam = F(cfg["lam_num"], cfg["lam_den"])
    q = F(cfg["q_num"], cfg["q_den"])
    rl = R * lam  # induction-tier growth base (597/400 at the filed rate)
    for k in [4078, 4100, 4127, 4158, 4200]:
        kp = kprime(k)
        sw = (k + 1) // 2
        t1_top = min(K0, kp)
        T1 = n[t1_top + 1] - 1  # telescoped sum_{j<=t1_top} s_j
        T2 = sum((F(s[j], j * j) for j in range(K0, min(kp, 4077) + 1)), F(0)) \
            if kp >= K0 else F(0)
        T3 = F(4, 3) * (rl / (rl - 1)) * rl ** kp  # closed induction tier
        nodip = s[k] * (q / 2) ** sw + q ** sw
        total = nodip + sw * (T1 + T2 + T3)
        if not total < s[k] * lam ** k:
            return False
    return True


def check_R12(cfg):
    slack = cfg["res_slack"]  # 1 = the compulsory +1 (correct), 0 = mutated
    exceeds_floor = False
    for s_len in range(1, 9):
        mod = 2 ** s_len
        for L in range(1, 41):
            for start in range(mod):
                hits = sum(1 for i in range(L) if (start + i) % mod == 0)
                if hits > L // mod + slack:
                    return False
                if hits > L // mod:
                    exceeds_floor = True
    return exceeds_floor


# ------------------------------------------------------------ evaluation

BASE_CFG = dict(q_num=197, q_den=100, rho_num=3, rho_den=5, K=4000,
                slack=2, theta_is_one=False, res_slack=1,
                lam_num=199, lam_den=200)


def evaluate(cfg, n, s, verbose=False):
    results = {}
    results["R1_N22_ENTROPY_EXACT"] = check_R1(cfg)
    results["R2_N22_TAIL_ENUM"] = check_R2(cfg)
    results["R3_CLASS_RECURSION"] = check_R3(n, s)
    results["R4_CERTS_C1_C5"] = check_R4(cfg)
    results["R5_SIGN_SITE_PAYMENT"] = check_R5(cfg, n)
    results["R6_END_TO_END_ACTUAL"] = check_R6(cfg, n, s)
    results["R7_UNIFORM_HEAD_6001"] = check_R7(n, s, verbose=verbose)
    results["R8_ETA_MINIMAL_81"] = check_R8()
    results["R9_TERMINAL_CONTROL"] = check_R9()
    results["R10_BOOTSTRAP_COVER"] = check_R10(n)
    results["R11_BOOTSTRAP_SPOT"] = check_R11(cfg, n, s)
    results["R12_RESIDUE_CEILING"] = check_R12(cfg)
    return results


MUTATIONS = {
    "entropy_rho_half": (dict(rho_num=1, rho_den=2), "R2_N22_TAIL_ENUM"),
    "theta_one": (dict(theta_is_one=True), "R6_END_TO_END_ACTUAL"),
    "sign_slack_one": (dict(slack=1), "R5_SIGN_SITE_PAYMENT"),
    "residue_slack_zero": (dict(res_slack=0), "R12_RESIDUE_CEILING"),
    "lambda_nine_tenths": (dict(lam_num=9, lam_den=10), "R11_BOOTSTRAP_SPOT"),
}


def main():
    print("occupancy pincer recheck: independent second certificate")
    n, s = build_classes(KMAX)

    base = evaluate(BASE_CFG, n, s, verbose=True)
    base_ok = all(base.values())
    for name, ok in base.items():
        print(f"{name}={'PASS' if ok else 'FAIL'}")

    mut_ok = True
    for mname, (delta, target) in MUTATIONS.items():
        cfg = dict(BASE_CFG)
        cfg.update(delta)
        res = evaluate(cfg, n, s)
        fired = not res[target]
        collateral = [p for p, ok in res.items() if not ok and p != target]
        status = f"FIRED:{target}" if fired else "DID_NOT_FIRE"
        if collateral:
            status += f" (also failed: {','.join(collateral)})"
        print(f"MUTATION_{mname}={status}")
        mut_ok = mut_ok and fired

    ok = base_ok and mut_ok
    print(f"BASE_PREDICATES={'PASS' if base_ok else 'FAIL'} "
          f"MUTATIONS={'PASS' if mut_ok else 'FAIL'}")
    print(f"STATUS={'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
