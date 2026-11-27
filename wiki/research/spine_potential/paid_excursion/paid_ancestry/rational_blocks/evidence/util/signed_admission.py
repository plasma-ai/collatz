"""Exact admission and source-payment witnesses; exploratory Fourier first tests.

No external data or random seeds. Integer admission is exact. Trigonometric
values are exploratory and are never used to certify an asymptotic bound.
"""

from fractions import Fraction as F
import cmath
import json
import math


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def coefficients(p, q, r, length):
    modulus = q**length
    invp = pow(p, -1, modulus)
    cs = []
    power = invp
    for _ in range(length):
        cs.append(-power % modulus)
        power = power * q * invp % modulus
    return modulus, cs, (r * sum(cs)) % modulus


def residue_set(p, q, r, length):
    modulus, cs, offset = coefficients(p, q, r, length)
    values = [offset]
    for c in cs:
        values += [(x + c) % modulus for x in values]
    return modulus, values


def verify_admission(p, q, r, v0, length):
    v = v0
    tape = []
    for _ in range(length):
        e = (-p*v-r) % q
        require(e in (0, 1), (p, q, r, v0, length, tape))
        tape.append(e)
        v = (p*v+r+e)//q
    return tape, v


def algebra():
    # The strict intermediate triangle inequality is false at equality.
    Z, C, tau, L, q = 8, 1, 0, 1, 8
    require(Z % q**L == 0 and not (C*Z < (C+tau)*Z), "D equality witness")
    rows = []
    for p, q, r in [(9, 8, 0), (2187, 2048, 0), (243, 128, 106)]:
        d = p-q
        allowed = [v for v in range(q) if (-p*v) % q in (r, r+1)]
        require(allowed == {9: [0, 7], 2187: [0, 221], 243: [18, 87]}[p],
                "exact restricted ceiling residues")
        overlap = (F(d, p), F(q, p))
        t = F(1, 2)
        successors = [F(p, q)*t-d*e/F(q) for e in (0, 1)]
        require(0 < successors[1] < successors[0] < 1, "branch ambiguity")
        # Inverse branches cover [0,1]. A positive overlap creates ambiguity,
        # not a hole or a unique beta transformation.
        require(F(d, p) < F(q, p), "cover overlap")
        modulus, residues = residue_set(p, q, r, 5)
        require(len(set(residues)) == 32, "binary admission collision")
        for v in residues:
            verify_admission(p, q, r, v or modulus, 5)
        rows.append({"p": p, "q": q, "r": r,
                     "overlap": list(map(str, overlap)),
                     "successors_at_half": list(map(str, successors))})
        # Fixed blocking retains interval coverage and hence does not restore
        # the unique-inverse step needed by the FLP argument.
        intervals = [(F(0), F(1))]
        for k in range(1, 8):
            intervals = sorted((F(q,p)*a+F(d*e,p), F(q,p)*b+F(d*e,p))
                               for a,b in intervals for e in (0,1))
            right = intervals[0][1]
            require(intervals[0][0] == 0, "left cover boundary")
            for a,b in intervals[1:]:
                require(a <= right, "blocked real hole")
                right = max(right,b)
            require(right == 1, "right cover boundary")
            require(sum(b-a for a,b in intervals) == F(2*q,p)**k, "cover multiplicity")
    # q=2 binary is the full ceiling alphabet; positive control.
    v = 1
    for _ in range(100):
        e = (-3*v) % 2
        v = (3*v+e)//2
    # Negative native fixed point, and nonordinary rational periodic control.
    require(F(9, 8)*(-1)+F(1, 8) == -1, "negative fixed point")
    v0, v1 = F(-8, 17), F(-9, 17)
    require(8*v1 == 9*v0 and 8*v0 == 9*v1+1, "01 periodic rational")
    first_ceiling = (9+8-1)//8
    first_carry = 8*first_ceiling-9
    require(first_carry == 7 and first_carry*(first_carry-1) == 42,
            "binary annihilator distinguishes full alphabet")
    print(json.dumps({"algebra": rows, "D_equality_witness": [8,1,0,1]}, sort_keys=True))


def fourier(max_length=16):
    import numpy as np

    # p=9,q=8. Multiplication h*cs stays below 2**64 for L<=16.
    # Positive low-frequency absolute contribution scaled by Y/M=2**(-L).
    # E_L = 2**(-L) sum_{1<=h<=2**L} |Ahat_L(h)|
    #     = sum_{h} prod_i |cos(pi h cs_i / 8**L)|.
    require(max_length <= 16, "uint64 multiplication bound")
    for length in range(2, max_length+1):
        modulus, cs, _ = coefficients(9, 8, 0, length)
        h = np.arange(1, 2**length+1, dtype=np.uint64)
        prod = np.ones(h.shape, dtype=np.float64)
        for c in cs:
            residues = (h*np.uint64(c)) % np.uint64(modulus)
            phase = residues.astype(np.float64)/modulus
            prod *= np.abs(np.cos(np.pi*phase))
        error = float(prod.sum())
        # Exact count in [1,4**L], with every ordinary source retained.
        _, values = residue_set(9, 8, 0, length)
        positive = [v for v in values if 1 <= v <= 4**length]
        for v in positive:
            verify_admission(9, 8, 0, v, length)
        print(json.dumps({"L": length, "E_low": error,
                          "E_over_heuristic": error/(4/math.pi)**length,
                          "positive_count": len(positive),
                          "positive_sources": sorted(positive),
                          "min_positive": min(v for v in values if v > 0)}, sort_keys=True), flush=True)


def fejer(max_length=20):
    import numpy as np

    for length in range(2, max_length+1):
        modulus, cs, _ = coefficients(9, 8, 0, length)
        require(modulus*2 < 2**64, "uint64 sum bound")
        values = np.zeros(1, dtype=np.uint64)
        for c in cs:
            values = np.concatenate((values, (values+np.uint64(c)) % np.uint64(modulus)))
        Y, H = 4**length, 2**(length-1)
        # S_L := sum_{a in A_L} (sin(pi H a/M)/(H sin(pi a/M)))**2.
        # Use distance to 0 on the circle to evaluate stably, including a=-1.
        distance = np.minimum(values, np.uint64(modulus)-values).astype(np.float64)
        x = distance/modulus
        weights = (np.sinc(H*x)/np.sinc(x))**2
        spatial = float(weights.sum())
        positive = sorted(int(v) for v in values[(values > 0) & (values <= Y)])
        require(len(positive) <= math.pi**2*spatial/4 + 1e-9, "Fejer majorant")
        row = {"L": length, "positive_count": len(positive),
               "positive_sources": positive, "fejer_mass": spatial,
               "fixed_atoms": 1+float((np.sinc(H/modulus)/np.sinc(1/modulus))**2),
               "sufficient_count_upper": math.pi**2*spatial/4}
        if length <= 12:
            h = np.arange(1, H, dtype=np.uint64)
            # Exact modular phases; floating trigonometry only after reduction.
            transform = np.ones(h.shape, dtype=np.complex128)
            for c in cs:
                phase = ((h*np.uint64(c)) % np.uint64(modulus)).astype(np.float64)/modulus
                transform *= 1+np.exp(2j*np.pi*phase)
            spectral = (2**length+2*float(((1-h.astype(float)/H)*transform.real).sum()))/H
            require(abs(spectral-spatial) <= 1e-9*max(1, spatial), "Fejer Fourier identity")
            row["spectral_mass"] = spectral
        print(json.dumps(row, sort_keys=True), flush=True)


def other_fejer(max_length=20):
    import numpy as np

    for p,q,r in [(2187,2048,0),(243,128,106)]:
        threshold = 4/math.pi**2 * math.log(q/2)/math.log(p/q)
        for length in range(2,max_length+1):
            modulus, values = residue_set(p,q,r,length)
            H, Y = 2**(length-1), (q//2)**length
            x = np.fromiter((min(v,modulus-v)/modulus for v in values),dtype=float)
            mass = float(((np.sinc(H*x)/np.sinc(x))**2).sum())
            positive = sorted(v for v in values if 1 <= v <= Y)
            require(len(positive) <= math.pi**2*mass/4+1e-9, "other Fejer majorant")
            for v in positive:
                verify_admission(p,q,r,v,length)
            print(json.dumps({"p":p,"q":q,"r":r,"L":length,
                              "mass":mass,"mass_over_L":mass/length,
                              "exclusion_threshold":threshold,
                              "positive_count":len(positive),
                              "positive_sources":positive},sort_keys=True),flush=True)


def source_payment():
    # Counts are exact. Each witness is followed from the same positive seed.
    # The finite orbit consequence is checked for every admissible L and J.
    cases = [(9,8,0,5545023), (9,8,0,891711488),
             (2187,2048,0,78783585312989),
             (2187,2048,0,647687378931034670733533),
             (243,128,106,258647), (243,128,106,6831634)]
    checked = 0
    for p,q,r,v0 in cases:
        states = [v0]
        tape = []
        while len(states) < 80:
            v = states[-1]
            e = (-p*v-r) % q
            if e not in (0,1):
                break
            tape.append(e)
            states.append((p*v+r+e)//q)
        N = len(states)-1
        require(N < 79, "unexpectedly long witness; do not truncate")
        B0 = F(v0) + F(r+1,p-q)
        for j,v in enumerate(states):
            require(v <= B0*F(p,q)**j, "same-source envelope")
        scale, offset, words = {
            9:(2,-5,["110","101"]),
            2187:(128,-17,["11110111000","11110110100"]),
            243:(36,31,["1110110","1101110"]),
        }[p]
        literal = scale*v0+offset
        require(literal > 0, "positive native original")
        for j,e in enumerate(tape):
            for bit in words[e]:
                require(literal % 2 == int(bit), ("literal parity", p, j, e))
                literal = (3*literal+1)//2 if literal % 2 else literal//2
            require(literal == scale*states[j+1]+offset, "native endpoint")
        for L in range(1,min(N,16)+1):
            M, vals = residue_set(p,q,r,L)
            Y = (q//2)**L
            positives = set(v for v in vals if 1 <= v <= Y)
            visited = [v for v in states[:N-L+1] if v <= Y]
            require(len(set(visited)) == len(visited), "positive expansion")
            require(set(visited) <= positives, "orbit amplification admission")
            require(len(visited) <= len(positives), "orbit amplification count")
            checked += 1
        print(json.dumps({"source_payment_case":[p,q,r,v0],"admitted_steps":N,
                          "native_original":scale*v0+offset,
                          "native_endpoint":literal,"states":states},sort_keys=True))
    print(json.dumps({"source_payment_checks":checked}))


def frequency_recursion():
    checked = 0
    def character_sum(values, h, modulus):
        return sum(cmath.exp(2j*math.pi*((h*v)%modulus)/modulus) for v in values)
    for p,q,r in [(9,8,0),(2187,2048,0),(243,128,106)]:
        for L in range(1,7):
            M, values = residue_set(p,q,r,L)
            MM, next_values = residue_set(p,q,r,L+1)
            a = pow(p,-1,MM)
            rebuilt = {(a*(q*v-r-e))%MM for v in values for e in (0,1)}
            require(rebuilt == set(next_values), "exact residue recursion")
            for h in range(1,min(2**L,10)):
                fac = cmath.exp(2j*math.pi*((-h*a*r)%MM)/MM)
                fac *= 1+cmath.exp(2j*math.pi*((-h*a)%MM)/MM)
                rhs = fac*character_sum(values,(h*a)%M,M)
                lhs = character_sum(next_values,h,MM)
                require(abs(lhs-rhs) < 1e-9, "Fourier recursion identity")
                checked += 1
    a = pow(9,-1,8**3)
    mapped = [h*a%(8**2) for h in range(1,4)]
    require(mapped == [57,50,43], "low-band nonclosure witness")
    print(json.dumps({"frequency_recursion_checks":checked,
                      "L2_to_L3_low_band_maps":mapped},sort_keys=True))
