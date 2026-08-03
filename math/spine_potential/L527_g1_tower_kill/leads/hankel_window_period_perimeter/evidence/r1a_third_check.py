#!/usr/bin/env python3
"""r1a_third_check.py -- RESOLVE 3.16 (W3, leg R).

This seat's OWN third implementation of both sides of THEOREM R1(a)
(frozen ramp lead, display read this session):

    nu(v) = -1 - rho * [ f_q(rho) - 2^(-g0) * f_q(rho * 2^(-h)) ]   in Z_2,

with q = 3^c / 2^(c+h), rho = 2^(d0+g0) / 3^(d0),
f_q(x) = sum_{n>=0} q^(-n(n+1)/2) x^n.

Side A -- the KERNEL carry recursion, transcribed from
lean/.../L601_TapeInfinitudeForm/Statement.lean read this session:
    carry:  C_0 = 0,  C_{N+1} = 3^{bit_N} * C_N + bit_N * 2^N
    ones:   O_N = sum_{k<N} bit_k
    nuPrefix_eq_neg_carry + norm_nuTerm_le:
        nu == -C_N * 3^(-O_N)  (mod 2^N),  so nu mod 2^M = that at N = M.

Side B -- the closed form, evaluated 2-adically: every term of
rho*f_q(rho) is 2^a/3^b with a = (c+h)*n(n+1)/2 + (d0+g0)*(n+1) and of
rho*2^(-g0)*f_q(rho*2^(-h)) is 2^a'/3^b' with
a' = (c+h)*n(n+1)/2 + (d0+g0)*n + d0 - h*n; both a, a' -> infinity
quadratically (increments asserted positive before truncation), so the
sums truncate exactly mod 2^M.

Points (fresh -- none is the attack's (30,1,1,1) point): on-corridor,
off-corridor, and the 3c = 2h boundary.  Modulus 2^300 (fresh -- the
attack used 2^512, the lead 200/700/1500 bits).

Mutations (each must FIRE, i.e. differ mod 2^64): wrong modulus
(3^c/2^c), dropped 2^(-g0) coefficient, wrong second point rho*2^(-h-1).

Run:  python3 r1a_third_check.py     Exit 0 iff PASS.
"""

import json
import sys

M = 300
POINTS = [(2, 3, 4, 1),    # on-corridor  (h/c = 0.25 < 0.585)
          (1, 2, 3, 5),    # off-corridor, beyond 3/2 (h/c = 1.67)
          (3, 1, 2, 3),    # boundary 3c = 2h
          (1, 1, 2, 1)]    # on-corridor small


def side_a_kernel(d0, g0, c, h, mod_bits):
    """-C_N * 3^(-O_N) mod 2^N at N = mod_bits, via the kernel recursion."""
    N = mod_bits
    mod = 1 << N
    C = 0
    O = 0
    pos = 0
    i = 0
    while pos < N:
        D_i, G_i = d0 + c * i, g0 + h * i
        for _ in range(D_i):           # ones
            if pos >= N:
                break
            C = 3 * C + (1 << pos)
            O += 1
            pos += 1
        for _ in range(G_i):           # zeros
            if pos >= N:
                break
            pos += 1
        i += 1
    inv3 = pow(3, -1, mod)
    return (-C * pow(inv3, O, mod)) % mod


def side_b_closed(d0, g0, c, h, mod_bits, wrong_modulus=False,
                  drop_g0=False, wrong_point=False):
    """-1 - rho*f_q(rho) + rho*2^(-g0)*f_q(rho*2^(-h))  mod 2^mod_bits."""
    mod = 1 << mod_bits
    inv3 = pow(3, -1, mod)
    ch = c if wrong_modulus else (c + h)   # q = 3^c / 2^ch
    acc = (-1) % mod

    # sum 1: rho * f_q(rho): term_n = 2^a / 3^b,
    #   a = ch*n(n+1)/2 + (d0+g0)(n+1), b = c*n(n+1)/2 + d0*(n+1)
    n = 0
    while True:
        a = ch * n * (n + 1) // 2 + (d0 + g0) * (n + 1)
        if a >= mod_bits:
            a_next = ch * (n + 1) * (n + 2) // 2 + (d0 + g0) * (n + 2)
            assert a_next > a, "exponent not increasing at truncation"
            break
        b = c * n * (n + 1) // 2 + d0 * (n + 1)
        acc = (acc - (1 << a) * pow(inv3, b, mod)) % mod
        n += 1

    # sum 2: rho * 2^(-g0) * f_q(rho * 2^(-h)): term_n = 2^a' / 3^b',
    #   a' = ch*n(n+1)/2 + (d0+g0)*n + d0 - hp*n, b' = c*n(n+1)/2 + d0*(n+1)
    hp = (h + 1) if wrong_point else h
    n = 0
    while True:
        a = ch * n * (n + 1) // 2 + (d0 + g0) * n + d0 - hp * n
        if drop_g0:
            a += g0                     # dropping 2^(-g0) multiplies by 2^g0
        if a >= mod_bits:
            a_next = (ch * (n + 1) * (n + 2) // 2 + (d0 + g0) * (n + 1)
                      + d0 - hp * (n + 1) + (g0 if drop_g0 else 0))
            assert a_next > a, "exponent not increasing at truncation"
            break
        assert a >= 0, "negative 2-adic valuation term"
        b = c * n * (n + 1) // 2 + d0 * (n + 1)
        acc = (acc + (1 << a) * pow(inv3, b, mod)) % mod
        n += 1
    return acc


checks = 0
failures = []
fired = {}
out = {}

for (d0, g0, c, h) in POINTS:
    ka = side_a_kernel(d0, g0, c, h, M)
    kb = side_b_closed(d0, g0, c, h, M)
    checks += 1
    if ka != kb:
        failures.append(f"({d0},{g0},{c},{h}): kernel != closed mod 2^{M}")
    out[f"({d0},{g0},{c},{h})"] = {"match_mod_2^300": ka == kb,
                                   "residue_low64_hex": hex(ka % (1 << 64))}

d0, g0, c, h = 2, 3, 4, 1
base = side_b_closed(d0, g0, c, h, 64)
fired["wrong_modulus"] = side_b_closed(d0, g0, c, h, 64,
                                       wrong_modulus=True) != base
fired["drop_g0"] = side_b_closed(d0, g0, c, h, 64, drop_g0=True) != base
fired["wrong_point"] = side_b_closed(d0, g0, c, h, 64,
                                     wrong_point=True) != base

ok = not failures and all(fired.values())
print("== r1a_third_check ==")
for k, v in out.items():
    print(f"  {k}: match={v['match_mod_2^300']}")
for name, f in fired.items():
    print(f"  mutation {name}: {'FIRED' if f else 'DID NOT FIRE'}")
for f in failures:
    print(f"  FAIL {f}")
with open("r1a_third_check_results.json", "w") as fh:
    json.dump({"checks": checks, "failures": failures, "fired": fired,
               "results": out}, fh, indent=1)
print(f"RESULT: {'PASS' if ok else 'FAIL'} ({checks} identity checks, "
      f"{len(failures)} failures, mutations "
      f"{'all fired' if all(fired.values()) else 'NOT all fired'})")
sys.exit(0 if ok else 1)
