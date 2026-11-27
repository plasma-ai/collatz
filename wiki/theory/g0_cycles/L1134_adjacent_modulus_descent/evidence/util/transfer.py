"""Exact local residue, height envelope and lifted transfer checks."""

from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import json


ROOT = next(p for p in Path(__file__).resolve().parents if (p / "wiki").is_dir())
WORD_PATH = ROOT / "wiki/theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/assets/word.json"


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def rotations(word, multiplier=3, offset=1):
    rho, power = 0, 1
    for exponent in word:
        rho = multiplier * rho + offset * power
        power <<= exponent
    delta = power - multiplier ** len(word)
    values = [rho]
    for exponent in word:
        nxt, rem = divmod(multiplier * values[-1] + offset * delta, 2**exponent)
        require(rem == 0, "exact rotated numerator")
        values.append(nxt)
    require(values.pop() == rho, "closed numerator cycle")
    return delta, values


def prefix(word, start, length, multiplier=3):
    c, power = 0, 1
    for t in range(length):
        c = multiplier * c + power
        power <<= word[(start + t) % len(word)]
    return power, multiplier**length, c


def local_residue(word, i, a, b):
    """Recover x_i mod 2^a 3^b from forward/backward word windows."""
    m2, m3 = 2**a, 3**b
    h, exponent = 0, 0
    while exponent < a:
        exponent += word[(i + h) % len(word)]
        h += 1
    _, three, c = prefix(word, i, h)
    r2 = -c * pow(three, -1, m2) % m2 if m2 > 1 else 0
    power, _, c = prefix(word, i - b, b)
    r3 = c * pow(power, -1, m3) % m3 if m3 > 1 else 0
    r = r2 + m2 * ((r3 - r2) * pow(m2, -1, m3) % m3) if m3 > 1 else r2
    return r, h


def tables(values, delta, modulus):
    """Exact normalized residue table, using no preselected indices."""
    inverse = pow(delta, -1, modulus)
    out = {}
    for i, j in combinations_with_replacement(range(len(values)), 2):
        total = values[i] + values[j]
        residue = total * inverse % modulus
        if residue not in out or total < out[residue][0]:
            out[residue] = total, i, j
    return out


def envelope(word):
    """One global scale and exact word-dependent multiplicative profiles.

    If h_i=3^i/2^E_i, then x_i/h_i increases from C to z*C.
    Computing only C brackets all phase heights without using rotated rho_i.
    """
    h, total = [], Fraction(0)
    two, three = 1, 1
    for e in word:
        h.append(Fraction(three,two))
        total += Fraction(two,3*three)
        two <<= e
        three *= 3
    z = Fraction(two,three)
    require(z>1, "positive cell in global envelope")
    c = total/(z-1)
    c_floor = c.numerator//c.denominator
    c_ceil = -(-c.numerator//c.denominator)
    return [c_floor*p for p in h], [z*c_ceil*p for p in h], z, c


def upper_table(residues,upper,modulus):
    out={}
    for i,j in combinations_with_replacement(range(len(upper)),2):
        r=(residues[i]+residues[j])%modulus
        value=upper[i]+upper[j]
        if r not in out or value<out[r][0]:
            out[r]=value,i,j
    matches={}
    for r,left in out.items():
        right=out.get(-r%modulus)
        if right and left[0]+right[0]<modulus:
            ids=tuple(sorted(left[1:]+right[1:]))
            matches[ids]=left[0]+right[0]
    return matches


def coarse_transfer_failure(word,values,delta,modulus):
    """Exhibit loss when one keeps only the least state at modulus M."""
    inv=pow(delta,-1,modulus)
    direct={}
    for i,x in enumerate(values):
        r=x*inv%modulus
        if r not in direct or x<direct[r][0]:direct[r]=(x,i)
    transferred={}
    for x,i in direct.values():
        j=(i+1)%len(word)
        s=values[j]*inv%modulus
        if s not in transferred or values[j]<transferred[s][0]:
            transferred[s]=(values[j],j)
    lost=[]
    for r,(x,j) in direct.items():
        if r not in transferred or x<transferred[r][0]:
            p=(j-1)%len(word)
            source_r=values[p]*inv%modulus
            kept=direct[source_r][1]
            lost.append({"source_residue":source_r,"discarded_phase":p,
                         "kept_phase":kept,"exponents":[word[p],word[kept]],
                         "successor_phase":j,"successor_residue":r,
                         "kept_successor_residue":values[(kept+1)%len(word)]*inv%modulus,
                         "height_difference_over_M":str(Fraction(values[p]-values[kept],modulus*delta))})
    require(bool(lost), "coarse transfer loses at least one minimum")
    return {"direct_support":len(direct),"transferred_support":len(transferred),
            "lost_count":len(lost),"first":lost[0]}


def signature_transfer(word, delta, values, a, b):
    """Propagate the least height for each residue by full signatures.

    A signature fixes the next exponent e and x modulo 2^e M. The affine
    formula is increasing within each signature, so taking its minimum is
    legitimate. Reducing to M first need not retain the right minimizer.
    """
    m = 2**a * 3**b
    lifted = {}
    inverse = {e: pow(delta, -1, 2**e * m) for e in set(word)}
    for i, x in enumerate(values):
        e = word[i]
        r = x * inverse[e] % (2**e * m)
        key = e, r
        if key not in lifted or x < lifted[key][0]:
            lifted[key] = x, i
    transferred = {}
    for (e, r), (x, i) in lifted.items():
        require((3*r+1) % 2**e == 0, "literal local valuation")
        s = ((3*r+1)//2**e) % m
        y = (3*x+delta)//2**e
        require(y == values[(i+1)%len(values)], "height transfer")
        if s not in transferred or y < transferred[s][0]:
            transferred[s] = y, (i+1)%len(values)
    direct = {}
    inv = pow(delta, -1, m)
    for i, x in enumerate(values):
        r = x*inv % m
        if r not in direct or x < direct[r][0]:
            direct[r] = x, i
    require(transferred == direct, "refined one-state minimum transfer is exact")
    return len(lifted)


def stripped(n, primes=(2,3)):
    n = abs(n)
    for p in primes:
        while n and n % p == 0:
            n //= p
    return n


def controls():
    cases=[(3,1,[2],1),(3,1,[1],-1),(3,1,[1,2],-5),
           (3,1,[1,1,1,2,1,1,4],-17),(3,-1,[1,2],5),
           (3,-1,[1,1,1,2,1,1,4],17),
           (5,1,[1,1,5],13),(5,1,[1,3,3],17)]
    for p,offset,w,start in cases:
        d,rs=rotations(w,p,offset)
        require(Fraction(rs[0],d)==start,"control start")
        require(all(r%d==0 for r in rs),"control is integral")
        for row in combinations_with_replacement(rs,4):
            n=sum(row)
            require(n and stripped(n,(2,p))>=abs(d),"control four-sum lower bound")
        for x,y in product(rs,repeat=2):
            for a,b,sgn in product(range(-2,3),range(-2,3),(1,-1)):
                n=2**max(-a,0)*p**max(-b,0)*x-sgn*2**max(a,0)*p**max(b,0)*y
                require(not n or stripped(n,(2,p))>=abs(d),"control weighted-pair lower bound")
    calibrations=[]
    for w in ([1,1,3],[2,1,2]):
        d,rs=rotations(w)
        certificate=next((i,j) for i,j in combinations(range(len(rs)),2)
                         if stripped(rs[i]-rs[j])<d)
        require(Fraction(stripped(rs[certificate[0]]-rs[certificate[1]]),d)
                == Fraction(1,5), "small-block fixture has the stated norm")
        calibrations.append({"word":w,"pair":certificate})
    return {"integer_controls":len(cases),"finite_small_block_examples":calibrations,
            "uniform_small_block_proof":False}


def l1058_family():
    def fixed(blocks):
        p,q,c=1,1,0
        for k,ell in blocks:
            pk,qk,ck=3**k,2**(k+ell),3**k-2**k
            p,q,c=pk*p,qk*q,pk*c+ck*q
        return Fraction(c,q-p)
    u,v=(2301,1346),(3631,2124)
    x,y=fixed([u,u,v]),fixed([v,u,u])
    d=x-y
    require(1024<x<2048 and 1024<y<2048,"L1058 trapping interval")
    require(d and d.numerator%2**2301==0,"shared forward prefix enforces dyadic divisibility")
    require(stripped(d.numerator)<stripped(d.denominator),"L1058 ordinary pair alternative")
    return {"blocks":[u,u,v],"pair_start_phases":[0,2*u[0]],
            "proven_v2_at_least":2301,"absolute_difference_below":1024,
            "status":"Ordinary-pair branch; no false four-sum assertion."}


def minimum_small(rs, d, m):
    inv = pow(d,-1,m)
    states = {}
    for i,x in enumerate(rs):
        r = x*inv % m
        if r not in states or x < states[r][0]:
            states[r] = x,i
    pairs = {}
    for r,(x,i) in states.items():
        for s,(y,j) in states.items():
            residue = (r+s)%m
            if residue not in pairs or x+y < pairs[residue][0]:
                pairs[residue] = x+y,i,j
    result = min(((x[0]+pairs[-r%m][0],tuple(sorted(x[1:]+pairs[-r%m][1:])))
                  for r,x in pairs.items() if -r%m in pairs),default=None)
    return None if result is None else (Fraction(result[0],m*d),result[1])



def verify():
    word = json.loads(WORD_PATH.read_text())
    delta, values = rotations(word)
    a, b = 4, 7
    modulus = 2**a * 3**b
    residues, depths = zip(*(local_residue(word,i,a,b) for i in range(len(word))))
    inverse = pow(delta,-1,modulus)
    require(list(residues) == [x*inverse%modulus for x in values], "local windows recover all residues")
    signatures = signature_transfer(word,delta,values,a,b)
    require(word[6] == word[184] == 2, "lost-lift pair has the same exponent")
    require([values[i]*inverse%modulus for i in (6,184)] == [1457,1457],
            "lost-lift pair has the same coarse residue")
    lifted_inverse = pow(delta,-1,4*modulus)
    require([values[i]*lifted_inverse%(4*modulus) for i in (6,184)]
            == [71441,1457], "lost-lift pair has different refined residues")
    require([values[i]//delta for i in (6,184)] == [697604245,742625],
            "lost-lift pair has the stated height ordering")
    require([values[i]*inverse%modulus for i in (7,185)] == [18589,1093],
            "lost-lift pair has different successor residues")
    lower,upper,z,c=envelope(word)
    require(all(lo<=Fraction(x,delta)<hi for lo,x,hi in zip(lower,values,upper)),
            "global profile bounds enclose every exact phase")
    envelope_matches=upper_table(residues,upper,modulus)
    require(bool(envelope_matches),"global envelope forces a match from local residues")
    table = tables(values,delta,modulus)
    candidates = {}
    ordered_matches = 0
    for r, left in table.items():
        right = table.get(-r%modulus)
        if right and left[0]+right[0] < modulus*delta:
            ordered_matches += 1
            ids = tuple(sorted(left[1:]+right[1:]))
            candidates[ids] = left[0]+right[0]
    require(bool(candidates), "complementary match constructed without selected indices")
    for ids in candidates:
        require(sum(word[(i-1)%len(word)]%2 for i in ids)==2,
                "ternary cancellation needs two odd and two even predecessor exponents")
    require(all(((4-2*j)%3==0)==(j==2) for j in range(5)),
            "complete four-sign ternary cancellation rule")
    result = {
        "K": len(word), "A": sum(word), "modulus": modulus,
        "forward_depth_max": max(depths), "backward_depth": b,
        "one_state_signatures": signatures, "pair_support": len(table),
        "ordered_complementary_matches": ordered_matches,
        "envelope_matches":[{"indices":ids,"upper_sum":str(value),
                             "upper_sum_floor":value.numerator//value.denominator}
                            for ids,value in envelope_matches.items()],
        "coarse_transfer_failure":coarse_transfer_failure(word,values,delta,modulus),
        "winners": [{"indices": ids, "norm": str(Fraction(stripped(n),delta)),
                     "sum_over_modulus_delta": str(Fraction(n,modulus*delta)),
                     "ceiling_heights": [(values[i]+delta-1)//delta for i in ids],
                     "state_residues": [residues[i] for i in ids],
                     "predecessor_exponents": [word[(i-1)%len(word)] for i in ids]}
                    for ids,n in sorted(candidates.items())],
        "ordinary_pair_minimum": str(min(Fraction(stripped(x-y),delta)
                                             for x,y in combinations_with_replacement(values,2) if x!=y)),
        "status": "Finite construction succeeds; no uniform coverage inference.",
        "l1058_family":l1058_family(),
        "controls":controls(),
    }
    return result
