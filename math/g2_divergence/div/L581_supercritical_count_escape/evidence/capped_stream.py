"""Compatibility exhibit for L581's door consumer: a CT-tame, H2-anchored
designed stream on which the strict candidate is PROVABLY capped -- the
word (100)^inf -- so the door bar's clause (iii) is not word-vacuous.

Claims verified exactly (Fractions / integer 2-adic valuations):

  C1  heights: A(3k) = (3/8)^k, peaks A(3k+1) = (3/2)(3/8)^k <= 3/2, so
      every N is 1-tame (word-CT at W=1) and A(N) -> 0
  C2  nu(N) <= 1 for every N (geometric ratio 3/8: only the latest odd
      height can sit below the current position) => S(N) <= 1/2 exactly
      (checked to N = 3000; the general bound is the 3-line geometric
      argument in the record)
  C3  the stream's exact 2-adic realizer is the period point x = 1/5
      (T: 1/5 -> 4/5 -> 2/5 -> 1/5, parity word (100)^inf, parity of a
      2-adic rational with odd denominator = parity of numerator*den^{-1}
      mod 2); its phase-0 points have v2(x+1) = 1 and D3 = 3 = 3*v2(x+1)
      computed over a full period + decay tail, i.e. every phase-0 time is
      a pd time of depth 1: word-H2 with V = 1, cofinally
  MC  mutation control: on the harmonic-ish slow schedule (descend by one
      net level per stage: word (100 100 ...) replaced by hover blocks),
      nu grows without bound -- the cap is load-bearing on geometric decay

Exact int/Fraction arithmetic, stdlib only; exit 0 = green. Run:
  python3 capped_stream.py
"""

import sys
from fractions import Fraction

FAIL = []


def check(name, ok, detail=""):
    tag = "PASS" if ok else "FAIL"
    print(f"[{tag}] {name}" + (f" -- {detail}" if detail else ""))
    if not ok:
        FAIL.append(name)


def A_seq(word):
    out = [Fraction(1)]
    O = 0
    for N, w in enumerate(word):
        O += w
        out.append(Fraction(3**O, 2 ** (N + 1)))
    return out


def S_nu(word, A, N):
    S = Fraction(0)
    nu = 0
    for j in range(N):
        if word[j] == 1 and A[j] < A[N]:
            S += A[N] / (3 * A[j])
            nu += 1
    return S, nu


L = 3000
word = ([1, 0, 0] * (L // 3))[:L]
A = A_seq(word)

ok_c1 = all(A[N] <= Fraction(3, 2) for N in range(L + 1))
ok_c1 &= all(A[3 * k] == Fraction(3, 8) ** k for k in range(L // 3))
check("C1 (100)^inf: A(3k)=(3/8)^k, all N 1-tame, heights -> 0", ok_c1)

ok_c2 = True
worst = Fraction(0)
for N in range(1, L + 1):
    S, nu = S_nu(word, A, N)
    if nu > 1 or S > Fraction(1, 2):
        ok_c2 = False
    worst = max(worst, S)
check("C2 nu <= 1 and S <= 1/2 for all N <= 3000", ok_c2,
      f"max S = {worst} (= 1/2 attained at odd-step exits)")

# C3: 2-adic period point 1/5
x = Fraction(1, 5)


def v2_frac(q):
    n = q.numerator
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def T_frac(q):
    # parity of a 2-adic rational with odd denominator
    odd = (q.numerator * pow(q.denominator, -1, 2)) % 2 == 1
    return (3 * q + 1) / 2 if odd else q / 2


orbit = [x]
for _ in range(60):
    orbit.append(T_frac(orbit[-1]))
par = [(q.numerator * pow(q.denominator, -1, 2)) % 2 for q in orbit[:9]]
ok_c3 = par == [1, 0, 0, 1, 0, 0, 1, 0, 0] and orbit[3] == x
# D3 at phase 0: max over k of 3*v2(T^k x + 1) - 2k; terms decay by -2k,
# period-3 values repeat, so max over one period + slack suffices
scores = [3 * v2_frac(orbit[k] + 1) - 2 * k for k in range(30)]
ok_c3 &= max(scores) == 3 and scores[0] == 3 and v2_frac(x + 1) == 1
check("C3 realizer 1/5: word (100)^inf, phase-0 pd at depth 1 (D3=3=3*v2)",
      ok_c3, f"v2(x+1)={v2_frac(x + 1)}, period scores {scores[:6]}")

# MC: the cap is load-bearing on geometric decay -- at the zero-decay
# extreme (the hovering mechanical word, decay rate 0), nu must break.
# (My first attempt used (10)*d blocks as the "hover"; each such block is
# x3/4 -- still geometric descent -- and the control could not fire, nu <= 2.
# A control that cannot fire is a defect: replaced with the true hover.)
pow3 = [1]
while len(pow3) < 500:
    pow3.append(pow3[-1] * 3)


def e_of(n):
    j = int(n * 0.6309297535714574)
    while pow3[j + 1] <= (1 << n):
        j += 1
    while pow3[j] > (1 << n):
        j -= 1
    return j


w_all = [e_of(n + 1) - e_of(n) for n in range(440)]
st = next(i for i in range(len(w_all) - 1)
          if w_all[i] == 1 and w_all[i + 1] == 1)
w_mut = w_all[st:st + 400]
A_m = A_seq(w_mut)
nu_max = 0
for N in range(1, len(w_mut) + 1):
    _, nu = S_nu(w_mut, A_m, N)
    nu_max = max(nu_max, nu)
check("MC zero-decay (mechanical hover) mutation: nu cap breaks "
      "(control fires)", nu_max > 10, f"max nu = {nu_max}")

print()
if FAIL:
    print("OVERALL FAIL:", FAIL)
    sys.exit(1)
print("OVERALL PASS")
