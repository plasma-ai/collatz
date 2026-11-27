"""First-return and amortized tail-capture tests, with exact tail bounds.

The slow-tail example is a formal real trajectory, not an ordinary positive
integer orbit. The binary fixture has one ordinary finite realizer; its
infinite extension is used only to price a formal tail.
"""

from fractions import Fraction as F
import json


def need(ok, message):
    if not ok:
        raise AssertionError(message)


N0, H = 32, 2048
rho, C, k, t = [F(1)], [F(0)], [0], [0]
words, deposits = [], []
for n in range(H):
    tau = F(N0*N0, 2*(n+N0)**2)
    w = "EEC" if rho[-1] >= tau else "EC"
    words.append(w)
    e = len(w)-1
    d = rho[-1]*F(2, 3)**e
    deposits.append(d)
    rho.append(rho[-1]*F(2**(e+1), 3**e))
    C.append(C[-1]+d)
    k.append(k[-1]+e)
    t.append(t[-1]+e+1)
    nn = n+1
    need(F(4*N0*N0, 9*(nn+N0)**2) <= rho[-1] <= F(N0*N0, (nn+N0)**2),
         "quadratic reciprocal multiplier envelope")
    need(F(16*N0*N0, 81*(n+N0)**2) <= d <= F(2*N0*N0, 3*(n+N0)**2),
         "quadratic deposit envelope")
    need(rho[-1] <= 1, "entire formal original floor")

rem_lo = F(16*N0*N0, 81*(H+N0))
rem_hi = F(2*N0*N0, 3*(H+N0-1))
cinf_lo, cinf_hi = C[-1]+rem_lo, C[-1]+rem_hi
word = "".join(words)
literal_a, literal_b = [1], [0]
for i, letter in enumerate(word):
    literal_a.append(3*literal_a[-1] if letter == "E" else literal_a[-1])
    literal_b.append(3*literal_b[-1] if letter == "E" else literal_b[-1]+2**i)
samples = []
for n in (0, 16, 32, 64, 128, 256, 512):
    slo, shi = cinf_lo-C[n], cinf_hi-C[n]
    need(slo >= F(16*N0*N0, 81*(n+N0)), "infinite lower tail bound")
    need(deposits[n]/slo <= F(27, 8*(n+N0)), "vanishing first-return capture")
    m = n+1
    while C[m]-C[n] < shi/2:
        m += 1
        need(m < H, "finite certified half-tail window")
    delta = C[m]-C[n]
    need(m-n >= F(4*(n+N0), 27), "linear return wait forced by half-tail")
    # T is the last E of macro n, so depth one and first return EC.
    T = t[n]+len(words[n])-2
    kT = k[n]+len(words[n])-2
    rhoT = rho[n]*F(2, 3)**(len(words[n])-2)
    z = 2  # A formal positive real initial value; no parity assertion.
    yT = (z+C[n])/rhoT
    ratio = 3**(k[m]-kT)
    need(k[m]-kT >= m-n, "literal endpoint exponent cost")
    col = ((1+C[n])*(z+C[m])+(1+C[m])*(z+C[n]))/delta
    end = (1+C[m])*(ratio*(z+C[m])+(z+C[n]))/delta
    need(end >= F(z, cinf_hi)*ratio, "exponential actual-endpoint price")
    # A later pair repairs this endpoint explosion. It does NOT repair
    # zero evaluation, or make its local representative smaller than z_t.
    latest_delta = C[m]-C[m-1]
    rolling_end = (1+C[m])*(3*(z+C[m])+(z+C[m-1]))/latest_delta
    need(latest_delta == rho[m]/2, "one-C last-return identity")
    state_m = (z+C[m])/rho[m]
    need(rolling_end <= 8*(1+C[m])*state_m, "linear-state rolling upper price")
    U = t[m]
    kk = 3*literal_a[U]*(1+C[m])
    finite_D = max((literal_a[j+1]*C[m]-literal_b[j+1])/kk
                   for j in range(T, U+1))
    need(0 < finite_D <= 3*rho[m]/(1+C[m]), "complete finite endpoint dual")
    endpoint_lower = (z+C[m])/finite_D
    need(endpoint_lower >= (1+C[m])*state_m/3, "linear-state endpoint lower price")
    need(endpoint_lower <= rolling_end, "priced primal and dual comparison")
    samples.append({"macro": n, "literal_cut_index": T,
                    "formal_state": float(yT), "first_capture_upper": float(deposits[n]/slo),
                    "universal_capture_upper": str(F(27, 8*(n+N0))),
                    "half_tail_macro": m, "return_wait": m-n,
                    "endpoint_ternary_exponent": k[m]-kT,
                    "column_zero_price": float(col),
                    "endpoint_zero_price_log2_lower": end.numerator.bit_length()-end.denominator.bit_length()-1,
                    "all_rows_endpoint_lower": float(endpoint_lower),
                    "rolling_pair_endpoint_upper": float(rolling_end),
                    "rolling_local_zero_price": float(state_m)})

# All positive-depth full-pd claims follow from a global depth <= 2 and
# selecting the last E of a run: depth 0 at h=1 and <=2 at h>=2.
depths = [0]*(len(word)+1)
for i in reversed(range(len(word))):
    if word[i] == "E":
        depths[i] = depths[i+1]+1
need(max(depths) == 2, "global formal depth bound")
pd_checks = 0
for n in range(0, H, 13):
    T = t[n]+len(words[n])-2
    need(depths[T] == 1 and depths[T+1] == 0, "selected full-pd template")
    for j in range(T, min(T+80, len(word))):
        need(3*depths[j] <= 3+2*(j-T), "formal full-pd finite check")
        pd_checks += 1

# A 64-block nonperiodic fixture and an EEC periodic formal tail.
labels = [i.bit_count() % 2 for i in range(64)]
ww = "".join("EEC" if e == 0 else "ECE" for e in labels)+"EEC"
aa, ee = [1], [0]
for i, letter in enumerate(ww):
    aa.append(3*aa[-1] if letter == "E" else aa[-1])
    ee.append(3*ee[-1] if letter == "E" else ee[-1]+2**i)
hh = len(ww)
z = (-ee[-1]*pow(aa[-1], -1, 2**hh)) % 2**hh
if z < 2:
    z += 2**hh
ys = [z]
for letter in ww:
    need((ys[-1] % 2 == 0) == (letter == "E"), "one ordinary binary fixture")
    ys.append(3*ys[-1]//2 if letter == "E" else (ys[-1]+1)//2)
cinf = F(ee[-1], aa[-1])+F(2**hh, aa[-1])*4
binary_captures = []
for T in range(hh-6):
    if ww[T] != "E":
        continue
    N = T
    while ww[N] == "E":
        N += 1
    e = N-T
    need(ww[N+1] == "E", "single C return in binary language")
    N += 1
    c, d = F(ee[T], aa[T]), F(ee[N], aa[N])
    RT = (cinf-c)*F(aa[T], 2**T)
    capture = (d-c)/(cinf-c)
    need(e <= 3 and RT <= 9, "bounded binary real shadow at E")
    need(capture >= F(8, 243), "uniform binary first-return capture")
    # Check the actual finite whole-original root and its full content.
    x0, x1 = 2**T*ys[T], 2**N*ys[N]
    from math import gcd
    gg = gcd(x0, x1)
    row = (x1//gg, -x0//gg)
    A = row[0]*aa[T+1]+row[1]*aa[N+1]
    B = row[0]*ee[T+1]+row[1]*ee[N+1]
    need(A % 2 == 1 and B == -z*A and gcd(A, B) == A,
         "whole ordinary binary zero-row content")
    binary_captures.append(capture)

print(json.dumps({"slow_formal_word": {"macro_count": H, "literal_length": len(word),
                  "counts": {w: words.count(w) for w in ("EC", "EEC")},
                  "C_infinity_interval": [float(cinf_lo), float(cinf_hi)],
                  "full_pd_checks": pd_checks, "samples": samples},
                 "binary_fixture": {"ordinary_z": z, "paid_literal_length": hh,
                  "first_return_checks": len(binary_captures),
                  "minimum_formal_capture": float(min(binary_captures)),
                  "proved_uniform_lower_bound": "8/243",
                  "infinite_extension_is_ordinary": False}}, indent=2))
