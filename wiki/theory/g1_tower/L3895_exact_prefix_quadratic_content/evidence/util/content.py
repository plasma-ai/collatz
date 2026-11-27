"""Exact all-prime content checks and retained original-source witnesses."""
from __future__ import annotations

import json
import math
from fractions import Fraction
from tools import Checker

CHECKER = Checker(quiet=True)


def need(ok, message):
    if not CHECKER.check(message, bool(ok)):
        raise AssertionError(message)


def val(x, p):
    need(x != 0, "valuation of zero")
    x = abs(x)
    n = 0
    while x % p == 0:
        n += 1
        x //= p
    return n


def poly(a, b, q, k, determinant=2):
    return [(k*b+q)**2+determinant*b*b,
            2*a*(b*(k*k+determinant)+k*q),
            a*a*(k*k+determinant)]


def evaluate(g, x):
    return sum(c*x**j for j, c in enumerate(g))


def check_case(prime, sigma, b, N, carry, k, bank=None, determinant=2):
    a = prime**sigma
    need(sigma >= 0 and N > 0, "allowed exponents")
    need(b % 2 and (sigma == 0 or b % prime), "primitive odd constant")
    need(carry % 2 and carry % prime, "unit odd carry")
    need(determinant % 4 == 2 and math.gcd(determinant, carry) == 1,
         "binary determinant and carry hypotheses")
    need((prime == 3 and determinant % 3 == 2)
         or (prime == 5 and determinant == 2), "base-prime branch")
    q = 2**N*carry
    P = poly(a, b, q, k, determinant)
    actual = math.gcd(*P)
    epsilon = int(k % 2 == 0)
    core = math.gcd(abs(carry), k*k+determinant)
    level = min(sigma, val(P[0], prime)) if prime == 3 else 0
    predicted = 2**epsilon*prime**level*core
    need(actual == predicted, "full content identity")
    H = max(evaluate(P, 1), evaluate(P, -1))
    need(H == sum(map(abs, P)), "full coefficient norm")
    displayed_norm = max(((a+b)*k+q)**2+determinant*(a+b)**2,
                         ((b-a)*k+q)**2+determinant*(b-a)**2)
    need(displayed_norm == H, "displayed endpoint norm including sign")
    G = [x//actual for x in P]
    need(math.gcd(*G) == 1, "primitive polynomial")
    if bank is not None:
        source = a*bank+b
        need(val(source, 2) == N, "unchanged actual source valuation")
        n = source//2**N
        F = (k*n+carry)**2+determinant*n*n
        need(evaluate(P, bank) == 2**(2*N)*F, "source identity")
        need(val(evaluate(G, bank), 2) == 2*N+2*(k % 2)-1,
             "exact primitive binary precision")
        if prime == 3:
            need(level == min(sigma, val(F, 3)), "integer-state root transport")
        ratio = Fraction(2**val(evaluate(G, bank), 2), sum(map(abs, G)))
        need(ratio <= max(1, bank*bank), "one-bank consumer")
    return level, core


def original_control(prime, eta, seed, steps=100):
    # Chart Y=(prime-2)x+eta. Odd: Y -> prime*Y/2;
    # even: Y -> (Y+eta)/2. Every ordinary letter is retained.
    bank = (prime-2)*seed+eta
    need(seed % 2 == 0 and bank % 2, "original odd chart bank")
    x, S, B = seed, 0, 0
    anchors = []
    for t in range(steps):
        odd = x % 2
        if odd:
            x = (prime*x+eta)//2
            S += 1
            B *= prime
        else:
            x //= 2
            B += eta*2**t
        need(prime**S*bank+B == 2**(t+1)*((prime-2)*x+eta),
             "complete ordinary prefix")
        # Start of an odd run: normalize its chart value by the complete
        # two-depth, as the odd-prefix bank convention requires.
        if not odd and x % 2 == 1 and B:
            g = math.gcd(prime**S, B)
            a, b = prime**S//g, B//g
            if a > 1:
                N = t+1+val((prime-2)*x+eta, 2)
                anchors.append((N, S, B, g, a, b))
    checked = 0
    for left, right in zip(anchors, anchors[1:]):
        N, S, B, g, a, b = left
        NN, SS, BB, gg, aa, bb = right
        D = SS-S
        delta = BB-prime**D*B
        need(delta % 2**N == 0, "complete toll")
        A = delta//2**N
        if A == 0 or val(A, prime) >= D:
            continue
        nu = val(A, prime)
        carry = A//prime**nu
        R = prime**(D+val(g, prime)-nu)
        need(aa == R*a and bb == R*b+2**N*carry, "good-reset coordinates")
        for k in (-11, -3, -1, 0, 1, 2, 5, 14):
            check_case(prime, val(a, prime), b, N, carry, k, bank)
            checked += 1
    need(checked > 0, "actual control must exercise good-reset identities")
    return {"prime": prime, "eta": eta, "seed": seed,
            "ordinary_steps": steps, "anchor_count": len(anchors),
            "exact_quadratics": checked}


def run_checks():
    # Algebra stress checks, not a search for a certificate or a new optimizer.
    sign_witness = poly(3, 1, 8, -1)
    need(sign_witness == [51, -30, 27]
         and sum(map(abs, sign_witness)) == 108,
         "negative endpoint controls the coefficient norm")
    check_case(3, 1, 1, 3, 1, -1)
    count, nontrivial_carry, ternary_caps = 0, 0, 0
    for prime in (3, 5):
        for sigma in (1, 2, 5):
            for b in (-11, -7, -1, 1, 7, 11):
                if b % prime == 0:
                    continue
                for N in (1, 4, 17):
                    for C in (-121, -35, -11, -7, -5, 1, 5, 7, 11, 35, 121):
                        if C % prime == 0:
                            continue
                        for k in (-13, -5, -3, -1, 0, 1, 2, 3, 5, 13):
                            level, core = check_case(prime, sigma, b, N, C, k)
                            count += 1
                            nontrivial_carry += core > 1
                            ternary_caps += prime == 3 and level == sigma
    print(json.dumps({"algebra_cases": count, "nontrivial_carry_cases": nontrivial_carry,
                      "full_ternary_caps": ternary_caps}), flush=True)
    adaptive_count = 0
    for C in (1, 5, 7, 11, 35, 121):
        t = 3 if C % 4 == 1 else 9
        D = t*C-1
        for k in (-11, -3, -1, 0, 1, 2, 5):
            level, core = check_case(3, 2, 5, 7, C, k, determinant=D)
            if abs(k) == 1:
                need(core == C, "entire carry is recovered")
            adaptive_count += 1
    print(json.dumps({"adaptive_content_cases": adaptive_count}), flush=True)
    for k in (-3, -1, 0, 1, 2, 5):
        check_case(3, 0, 3, 2, 5, k, bank=1)
    print(json.dumps({"sigma_zero_cases": 6}), flush=True)
    for args in ((3, 1, 54), (3, -1, 34), (5, 1, 14)):
        print(json.dumps(original_control(*args)), flush=True)

    bank = 162657483236542321863490658886224282742037
    N, S, B = 89, 59, 118768198075142842665
    g = math.gcd(3**S, B)
    a, b = 3**S//g, B//g
    R = 3**(31+val(g, 3)-12)
    k = -617673396334404+R
    level, core = check_case(3, val(a, 3), b, N, 1, k, bank)
    need(level == 14 and core == 1, "retained large-prefix candidate")
    print(json.dumps({"core_one": {"k": k, "level": level, "carry_content": core}}), flush=True)

    # An unchanged actual prefix with gaps E O E E and depths 2,3,4.
    # Its complete toll is 15, so the reduced carry is C=5.
    M = ((2**15-1045)*pow(729, -1, 2**16)) % 2**16
    x = 4*M-1
    word = [1]*2+[0, 1, 0, 0]+[1]*3+[0, 1, 0, 0]+[1]*4
    for bit in word:
        need(x % 2 == bit, "literal adaptive-test source word")
        x = (3*x+1)//2 if bit else x//2
    need(x % 2 == 0, "complete last depth")
    a, b, N, C, k = 9, 5, 7, 5, 1
    need(val(a*M+b, 2) == N and val(729*M+1045, 2) == 15,
         "actual adjacent prefix valuations")
    check_case(3, 2, b, N, C, k, M)
    comparisons = []
    for D in (2, 14):
        P = poly(a, b, 2**N*C, k, D)
        content = math.gcd(*P)
        G = [x//content for x in P]
        value = evaluate(G, M)
        comparisons.append({"determinant": D, "content": content, "G": G,
                            "source_value": value, "valuation": val(value, 2),
                            "ratio": str(Fraction(2**val(value, 2), sum(map(abs, G))))})
    need(comparisons[0]["ratio"] == "8192/107027"
         and comparisons[1]["ratio"] == "8192/21523",
         "adaptive determinant improvement")
    print(json.dumps({"adaptive_first_test": {"bank": M, "ordinary_seed": 4*M-1,
                      "literal_word": word, "U": [a, b], "V": [729, 1045],
                      "N": [7, 15], "C": C, "comparisons": comparisons}}), flush=True)

    # All-order control family: the literal 1 -> 2 -> 1 cycle, bank M=1,
    # depth one, N=2s, U=3^s X+(4^s-3^s), R=3, C=1.
    for sigma in (2, 10, 64):
        a, N, M = 3**sigma, 2*sigma, 1
        q = 2**N
        b = q-a
        check_case(3, sigma, b, N, 1, -1, M)
        P = poly(a, b, q, -1)
        need(math.gcd(*P) == 1 and all(v >= 0 for v in P), "primitive cycle candidate")
        need(sum(P) == evaluate(P, M) == 2*q*q, "cycle ratio exactly one")
        # Variable determinant, full ternary content, same ratio exactly one.
        k, D = 1, 2*a-4
        need(D % 4 == 2 and D % 3 == 2, "admissible determinant branches")
        PP = poly(a, b, q, k, D)
        need(math.gcd(*PP) == a and sum(PP)//a == 2*q*q,
             "full ternary dividend paid by determinant")
        need((k+1)**2+D == 2*a, "positive norm modular floor")
    print(json.dumps({"cycle_control": {"sigma_checks": [2, 10, 64],
                      "identity": "E=J=1 at every sigma>=2",
                      "variable_D": "k=1, D=2*3^sigma-4 gives full ternary content",
                      "scope": "actual bounded cycle; depths do not tend to infinity"}}), flush=True)
