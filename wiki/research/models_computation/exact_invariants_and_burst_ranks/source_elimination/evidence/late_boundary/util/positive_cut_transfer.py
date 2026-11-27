"""Exact finite checks supporting the stated mathematical proofs."""
from fractions import Fraction
import random,time
from .boundary import fixed_case,source_path,need,N0,P

def positive_shadow_tests():
    need(3**50 > 2**79, "positive shadow exponent lower bound")
    need(3**10 < 2**16, "whole positive rank O loss")
    count = 0
    for k in range(1, 81):
        stack = [(k, 0, 0, 1, 0)]
        while stack:
            h, p, q, u, b = stack.pop()
            count += 1
            need(3**p*h == u*k-b, "whole ordinary shifted shadow")
            if k == 1:
                need(h == 1 and p == 0, "zero physical shadow has E only")
            else:
                need(h >= 2 and u*(k-1) >= 3**p,
                     "positive physical ancestor supplies exact multiplier bound")
            if p+q == 18:
                continue
            stack.append((2*h-1, p, q+1, 2*u, 2*b+3**p))
            if h % 3 == 0:
                stack.append((2*h//3, p+1, q, 2*u, 2*b))
    # Literal full positive integers, through and past the symbolic reserve.
    rng = random.Random(19487)
    literal = 0
    for f in range(1, 13):
        for k in range(1, 41):
            for mode in range(6):
                h, sh, p, u, b = 3**f+k, k, 0, 1, 0
                at_boundary = None
                for ell in range(36):
                    if p <= f:
                        need(h == u*3**(f-p)+sh, "literal pre-reserve decomposition")
                        need(sh >= 1, "ordinary positive shifted shadow")
                        if k > 1:
                            need(h*(k-1) >= 3**f, "literal pre-reserve price")
                        if p == f and at_boundary is None:
                            at_boundary = h
                    if at_boundary is not None:
                        need(h*3**(p-f) >= at_boundary*2**(p-f),
                             "post-reserve uses only the FULL positive rank")
                    take_o = h % 3 == 0 and (mode == 0 or rng.randrange(3) != 0)
                    if take_o:
                        h = 2*h//3
                        if p < f:
                            need(sh % 3 == 0, "pre-reserve whole shadow divisor")
                            sh = 2*sh//3
                        p += 1
                        u *= 2
                        b *= 2
                    else:
                        h = 2*h-1
                        if p <= f:
                            sh = 2*sh-1
                        u *= 2
                        b = 2*b+3**p
                    literal += 1
    return {"ordinary_prefixes": count, "literal_steps": literal}

def zero_carry_tests():
    # This is an affine 2-adic identity for ALL words, not a continuation of
    # ordinary shadow nativity beyond the homogeneous 3-reserve.
    states = 0
    stack = [(0, 0, 0, 0)]
    while stack:
        ell, p, b, last_E = stack.pop()
        states += 1
        if last_E:
            v2b = (b & -b).bit_length()-1
            need(v2b == ell-last_E < ell,
                 "unique last E controls the exact 2-adic valuation of b")
            need(b % 2**ell != 0,
                 "no integer k can satisfy b=2^ell*k if an E occurs")
        else:
            need(b == 0, "all-O words preserve zero carry only")
        if ell == 14:
            continue
        stack.append((ell+1, p+1, 2*b, last_E))
        stack.append((ell+1, p, 2*b+3**p, ell+1))
    for f in range(1, 81):
        H = 3**f
        for _ in range(f):
            need(H % 3 == 0, "pure homogeneous full divisor")
            H = 2*H//3
        need(H == 2**f and H % 2 == 0 and H % 3,
             "zero-carry construction ends at a canonical donor")
        x = H-1
        for _ in range(f):
            need(x % 2 == 1, "zero-carry donor forward word is native")
            x = (3*x+1)//2
        need(x == 3**f-1, "zero-carry construction has the stated meeting")
    return {"formal_words": states, "literal_zero_carry_donors": 80}

def controls():
    rows = []
    for a, c, start in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        x = start
        seen, orbit = set(), []
        while x not in seen:
            seen.add(x)
            orbit.append(x)
            if x % 2:
                y = (a*x+c)//2
                need(a*(x+1) == 2*(y+1)+a-c-2,
                     "literal control inverse shifted affine term")
                need(a-c-2 == 2,
                     "the control does not have the zero additive odd inverse")
                x = y
            else:
                x //= 2
        need(x == start, "complete known control cycle survives")
        rows.append({"a": a, "c": c, "orbit": orbit, "return": x})
    return rows

def exceptional_panel(A, src, horizon):
    """All exceptional centers, all exponent shifts, all same clocks.

    Compare homogeneous exponents and physical constants separately.  Their
    simultaneous equality is exact at the huge original exponent; no cutoff
    or price filter is used.  A first hit extends by deterministic evolution.
    """
    need(A-horizon >= horizon+10, "unequal homogeneous powers dominate constants")
    hits = []
    tested = 0
    modulus = 2**horizon
    for shift in range(-horizon, horizon+1):
        residue = pow(3, A+shift, modulus)
        for center in (1, 5, 7, 10):
            x = (residue-center) % modulus
            c, o = -center, 0
            tested += 1
            for t, (so, sc, sw) in enumerate(src, 1):
                if x % 2:
                    x = (3*x+1)//2
                    c = 3*c+2**(t-1)
                    o += 1
                else:
                    x //= 2
                if so == shift+o and sc == c:
                    hits.append({"center": center, "shift": shift, "first_clock": t})
                    break
    need(hits == [{"center": 10, "shift": 0, "first_clock": 1}],
         "only the actual source re-entry, including the zero-shifted-shadow repair")
    return {"templates": tested, "horizon": horizon, "hits": hits,
            "centers": [1, 5, 7, 10], "exponent_shifts": [-horizon, horizon]}

def entry_samples(A, src, s):
    """Sample full native entry words; theorem does not depend on samples."""
    a, c, source_word = src[s-1]
    B = c+2**s
    E = A+a
    rng = random.Random(901+s)
    outcomes = {"positive": 0, "zero": 0, "negative_critical": 0,
                "negative_other": 0}
    samples = []
    for mode in range(258):
        v = B*pow(2**s, -1, 3**(s+1)) % 3**(s+1)
        p, b, word = 0, 0, ""
        for ell in range(s):
            if mode == 0:
                ch = "E"
            elif mode == 1:
                ch = source_word[::-1][ell]
            else:
                ch = "O" if v % 3 == 0 and rng.randrange(3) else "E"
            if ch == "O":
                need(v % 3 == 0, "whole actual O divisor")
                p += 1
                v = 2*v//3 % 3**(s+1-p)
                b *= 2
            else:
                v = (2*v-1) % 3**(s+1-p)
                b = 2*b+3**p
            word += ch
        need((B-b) % 3**p == 0, "integral terminal shadow after clearing 2^s")
        k = (B-b)//3**p
        F = E-p
        need(1-13*3**s < k <= 3**s, "uniform signed entry bound")
        need(F >= A-s >= 1000*(s+1), "retained enormous homogeneous reserve")
        category = ("positive" if k > 0 else "zero" if k == 0 else
                    "negative_critical" if 1-k in (5, 7, 10) else "negative_other")
        outcomes[category] += 1
        if mode <= 1:
            samples.append({"mode": "all_E" if mode == 0 else "actual_reverse",
                            "k": k, "p": p, "F_minus_A": F-A,
                            "word_length": len(word), "category": category})
        if mode == 0:
            need(k == c+1 and k > 1, "concrete positive-shadow entry")
        if mode == 1:
            need(k == -9 and F == A, "same original is recovered, both clocks")
    return {"cut": s, "source_odds": a, "physical_C": c, "shifted_B": B,
            "outcomes": outcomes, "distinguished": samples}

def run_checks():
    started = time.monotonic()
    case = fixed_case()
    j = case['j']
    N = N0 + P * j
    A = 2 * N // 3 + 2
    need(N % 6 == 0, 'same original parameter parity')
    need(N >= 3 * 1024 + 18 and A + 1024 < N - 3, 'any zero-carry entry in the panel would be below the original lower price')
    src = source_path(A, 1024)
    first_B = next((t for t, (_, c, _) in enumerate(src, 1) if c + 2 ** t > 0))
    first_C = next((t for t, (_, c, _) in enumerate(src, 1) if c > 0))
    for s, (a, c, _) in enumerate(src, 1):
        need(-10 * 3 ** s <= c <= 3 ** s - 2 ** s, 'all-source physical constant bounds')
    out = {'same_original_j': j, 'N': N, 'A': A, 'positive_shadow_tests': positive_shadow_tests(), 'zero_carry_tests': zero_carry_tests(), 'controls': controls(), 'first_positive_shifted_cut': first_B, 'first_positive_physical_cut': first_C, 'entries': [entry_samples(A, src, s) for s in (512, 1024)], 'exceptional_panel': exceptional_panel(A, src, 1024), 'scope': 'Author tests for the all-word positive-entry barrier and its all-sign backtracking corollary at cuts <=1024; no universal source supplier.'}
    out['seconds'] = time.monotonic() - started
    return out
