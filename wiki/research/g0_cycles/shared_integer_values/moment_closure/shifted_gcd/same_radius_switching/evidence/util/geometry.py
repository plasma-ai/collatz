"""Exact finite checks for the geometric and difference constructions.

The large-word claims have mathematical existence proofs; no astronomical
word is expanded or certified by a small control.
"""

from .checks import require
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd
from pathlib import Path
import json

from .contexts import K, System, rot

ASSETS = Path(__file__).resolve().parents[1] / "assets"
A, B = 3**266, 2**422
ALPHA, BETA = F(A, B), F(3*A, 2*B)


def compose(word, system):
    p, q, s = 1, 1, 0
    for x in word:
        aa, bb = 3**system.r(x), 2**system.s(x)
        p, q, s = aa*p, bb*q, aa*s+bb*q
    return p, q, s


def words_of_weight(length, weight):
    for pos in combinations(range(length), weight):
        word = [0]*length
        for j in pos:
            word[j] = 1
        yield tuple(word)


def geometric_control_constants():
    """Check exact slopes, the union bound, and the retained factor seven."""
    lp = ALPHA**3 * BETA**7
    lm = ALPHA**4 * BETA**6
    require(lp ** 16 > 2 and lm ** 16 < F(1, 2), 'geometry.py: lp ** 16 > 2 and lm ** 16 < F(1, 2)')
    require(ALPHA * BETA ** 2 < 1, 'geometry.py: ALPHA * BETA ** 2 < 1')
    require(ALPHA ** 10 > F(1, 32), 'geometry.py: ALPHA ** 10 > F(1, 32)')
    require(F(3, 4) < ALPHA < 1 < BETA < F(6, 5), 'geometry.py: F(3, 4) < ALPHA < 1 < BETA < F(6, 5)')
    require(3 ** 266 < 2 ** 422 and 3 ** 267 < 2 ** 424, 'geometry.py: 3 ** 266 < 2 ** 422 and 3 ** 267 < 2 ** 424')
    require(120 ** 3 > 2 ** 20, 'geometry.py: 120 ** 3 > 2 ** 20')
    h = 2**18
    # If L <= ell(D), the context modulus is below the lower phase height.
    # Using ell(D) <= 512+D/8192, check the constant and slope separately.
    require(425 + 424 * 512 < h - 6, 'geometry.py: 425 + 424 * 512 < h - 6')
    require(F(424, 8192) < F(1, 16), 'geometry.py: F(424, 8192) < F(1, 16)')
    require(h - 6 - 425 - 424 * 511 == 45049, 'geometry.py: h - 6 - 425 - 424 * 511 == 45049')
    require(20 * 8193 < 2 ** 18, 'geometry.py: 20 * 8193 < 2 ** 18')
    # sum (r+1)^3 2^(-r/4) <= 256*sum (k+1)^3/2^k
    # and the latter generating function equals 52.
    x = F(1,2)
    cube_series = (1+4*x+x*x)/(1-x)**4
    require(cube_series == 52, 'geometry.py: cube_series == 52')
    series_bound = 256*cube_series
    require(series_bound < 2 ** 14, 'geometry.py: series_bound < 2 ** 14')
    bad_bound = F(series_bound, 2**43)
    require(bad_bound < F(1, 2 ** 29), 'geometry.py: bad_bound < F(1, 2 ** 29)')
    require(F(31, 32) ** 16 > F(1, 2), 'geometry.py: F(31, 32) ** 16 > F(1, 2)')
    reciprocal_bound=F(256,(A*B)**3*(A*B-4))
    require(F(1, 2 ** (h - 16)) < reciprocal_bound, 'geometry.py: F(1, 2 ** (h - 16)) < reciprocal_bound')
    complexity_length = 80
    distinct_windows = 3334*complexity_length+1
    # Disjoint 8-block windows in the weight-seven region are independent.
    # Each is uniform on 120^8 possibilities, regardless of height tests.
    complexity_bad = F(comb(distinct_windows,2),120**8)
    require(complexity_bad < F(1, 2 ** 20), 'geometry.py: complexity_bad < F(1, 2 ** 20)')

    # With m,n divisible by six, D = 0 mod 7. The actual K is a unit.
    require(K % 7 != 0, 'geometry.py: K % 7 != 0')
    require(pow(3, 266, 7) * pow(pow(2, 422, 7), -1, 7) % 7 == 4, 'geometry.py: pow(3, 266, 7) * pow(pow(2, 422, 7), -1, 7) % 7 == 4')
    require(pow(3, 267, 7) * pow(pow(2, 423, 7), -1, 7) % 7 == 6, 'geometry.py: pow(3, 267, 7) * pow(pow(2, 423, 7), -1, 7) % 7 == 6')
    for m,n in ((60,36),(60,42),(120,78),(180,120)):
        require((pow(2, 422 * m + n, 7) - pow(3, 266 * m + n, 7)) % 7 == 0, 'geometry.py: (pow(2, 422 * m + n, 7) - pow(3, 266 * m + n, 7)) % 7 == 0')
    distributions = {}
    for weight in (6,7):
        counts = Counter()
        for word in words_of_weight(10,weight):
            c = 0
            for bit in word:
                c = ((4 if bit == 0 else 6)*c+1) % 7
            counts[c] += 1
        require(sum(counts.values()) == comb(10, weight), 'geometry.py: sum(counts.values()) == comb(10, weight)')
        max_atom = F(max(counts.values()),comb(10,weight))
        require(max_atom + bad_bound + complexity_bad < 1, 'geometry.py: max_atom + bad_bound + complexity_bad < 1')
        distributions[str(weight)] = dict(counts=dict(sorted(counts.items())),
                                          maximum_atom=str(max_atom))
    return dict(H=h,block_length=10,block_weights=[7,6],
                matching_event_bound='2^(40-L/4)',
                bad_probability_bound=str(bad_bound),
                looser_bad_bound='<2^-29',
                modulus_upper_bound='2^(425+424L)',
                height_lower_bound='2^(H-6+d/16)',
                comparison_length='512+floor(D/8192)',
                complexity_length=complexity_length,
                distinct_complexity_windows=distinct_windows,
                complexity_bad_probability=str(complexity_bad),
                modulo_seven=distributions,K_mod_7=K%7,
                word_is_existential=True,expanded_word_not_generated=True)


def wrap_coboundary():
    """The full-period-radius raw wrap coordinate is a phase difference.

    Identity holds for rational closed words too; integer-coordinate claims
    are tested on genuine changed-K ordinary examples separately.
    """
    sy = System(422,156,K)
    tested = 0
    for length in range(2,8):
        for word in product((0,1),repeat=length):
            if len(set(word)) != 2:
                continue
            p,q,s = compose(word,sy)
            if q < p:
                continue
            for phase in range(length):
                w = rot(word,phase)
                z = sy.fixed(w)[2]
                zn = sy.fixed(rot(w,1))[2]
                wrap = w+w[1:]
                pw,qw,sw = compose(wrap,sy)
                dw = qw-pw
                modulus = 2*p*q//3**w[0]
                raw = F(dw*z-K*sw,modulus)
                require(raw == (zn - z) / (2 * A), 'geometry.py: raw == (zn - z) / (2 * A)')
                cc = (B-A) if w[0] == 0 else (3*A-2*B)
                require(raw.denominator == z.denominator // gcd(z.denominator, cc), 'geometry.py: raw.denominator == z.denominator // gcd(z.denominator, cc)')
                # In the C-implied target use Y=Z/5, and raw/5 at the
                # original-K source. Both neighboring coordinates matter.
                y = z/5
                require((raw / 5).denominator == y.denominator // gcd(y.denominator, cc), 'geometry.py: (raw / 5).denominator == y.denominator // gcd(y.denominator, cc)')
                tested += 1
    ordinary = []
    for const,word in ((5,(0,1)),(13,(0,0,1)),(15,(0,1)),(25,(0,1))):
        toy = System(2,1,const)
        z = toy.fixed(word)[2]
        if z.denominator != 1 or z <= 0:
            continue
        values=[]
        raw_coords=[]
        content=[]
        for phase in range(len(word)):
            w = rot(word,phase)
            z,zn = toy.fixed(w)[2],toy.fixed(rot(w,1))[2]
            p,q,s = compose(w,toy)
            pw,qw,sw = compose(w+w[1:],toy)
            d = qw-pw
            mm = 2*p*q//3**w[0]
            raw = F(d*z-const*sw,mm)
            require(raw == (zn - z) / 6 and raw.denominator == 1, 'geometry.py: raw == (zn - z) / 6 and raw.denominator == 1')
            gg = gcd(abs(d),const*sw)
            require(gg == gcd(abs(d), abs(raw.numerator)), 'geometry.py: gg == gcd(abs(d), abs(raw.numerator))')
            zr = toy.fixed(w+w[1:])[2]
            reduced = (zr.denominator*z-zr.numerator)/mm
            require(reduced == (1 if d > 0 else -1) * raw / gg, 'geometry.py: reduced == (1 if d > 0 else -1) * raw / gg')
            require(reduced.denominator == 1, 'geometry.py: reduced.denominator == 1')
            values.append(str(z))
            raw_coords.append(str(raw))
            content.append(str(gg))
        require(sum(map(F, raw_coords)) == 0, 'geometry.py: sum(map(F, raw_coords)) == 0')
        ordinary.append(dict(K=const,word=list(word),values=values,
                             raw_coordinates=raw_coords,cancellations=content))
    require(ordinary, 'geometry.py: ordinary')
    return dict(rational_phase_tests=tested,ordinary_changed_K_controls=ordinary)


def ordinary_branch_reachability():
    """Keep the actual K normalization and its five-divisible zero sources."""
    require(K % 5 == 0 and K % 25 != 0, 'geometry.py: K % 5 == 0 and K % 25 != 0')
    actual, reduced = System(422,156,K),System(422,156,K//5)
    rows,qualified = 0,0
    for radius in range(4):
        for context in product((0,1),repeat=2*radius+1):
            rho,mm=actual.context(context)
            eta,mm0=reduced.context(context)
            require(mm == mm0 and gcd(mm, 5) == 1, 'geometry.py: mm == mm0 and gcd(mm, 5) == 1')
            carry,rem=divmod(5*eta,mm)
            require(rem == rho and 0 <= carry <= 4, 'geometry.py: rem == rho and 0 <= carry <= 4')
            require((rho % 5 == 0) == (5 * eta < mm) == (carry == 0), 'geometry.py: (rho % 5 == 0) == (5 * eta < mm) == (carry == 0)')
            endpoint_actual,endpoint_scaled=rho,5*eta
            for bit in context[radius:]:
                endpoint_actual=actual.step(endpoint_actual,bit)
                endpoint_scaled=actual.step(endpoint_scaled,bit)
            if carry:
                diff=endpoint_scaled-endpoint_actual
                require((diff & -diff).bit_length() - 1 == 1 + (carry & -carry).bit_length() - 1, 'geometry.py: (diff & -diff).bit_length() - 1 == 1 + (carry & -carry).bit_length() - 1')
                va=(endpoint_actual&-endpoint_actual).bit_length()-1
                vs=(endpoint_scaled&-endpoint_scaled).bit_length()-1
                require(not (va in (422, 423) and vs in (422, 423)), 'geometry.py: not (va in (422, 423) and vs in (422, 423))')
            if rho%5==0:
                require(rho == 5 * eta, 'geometry.py: rho == 5 * eta')
                qualified+=1
            rows+=1
    # Actual exclusion is not inferred from the one-fifth enclosure:
    # offset 25 with the toy slopes has a genuinely ordinary scaled cycle.
    toy,reduced_toy=System(2,1,25),System(2,1,5)
    word=(0,1)
    controls=[]
    for i in range(2):
        w=rot(word,i)
        context=(w[1],w[0],w[1])
        rho,mm=toy.context(context)
        eta,_=reduced_toy.context(context)
        require(rho == toy.fixed(w)[2] == 5 * eta, 'geometry.py: rho == toy.fixed(w)[2] == 5 * eta')
        require(5 * eta < mm, 'geometry.py: 5 * eta < mm')
        nxt=context[1:]+(w[0],)
        rhop,mmp=toy.context(nxt)
        require(toy.step(rho, w[0]) == rhop, 'geometry.py: toy.step(rho, w[0]) == rhop')
        require(rhop % 5 == 0, 'geometry.py: rhop % 5 == 0')
        controls.append(dict(context=list(context),Z=rho,Y=eta,M=mm,
                             actual_carry=0,reduced_carry=0))
    return dict(contexts_checked=rows,qualified_actual_K_sources=qualified,
                changed_K_toy_cycle=controls)


def native_controls():
    """Native sign/multiplier cycles retain the raw coboundary identity."""
    out=[]
    for prime,const,values in ((3,-1,(14,20)),
                               (5,1,(66,166,416)),
                               (5,1,(86,216,136))):
        exps=tuple((z&-z).bit_length()-1 for z in values)
        def coeff(exponents):
            p,q,s=1,1,0
            for e in exponents:
                p,q,s=prime*p,(1<<e)*q,prime*s+(1<<e)*q
            return p,q,s
        raw=[]
        for i,z in enumerate(values):
            w=rot(exps,i)
            zn=values[(i+1)%len(values)]
            require(prime * (z >> w[0]) + const == zn, 'geometry.py: prime * (z >> w[0]) + const == zn')
            p,q,s=coeff(w)
            require(F(const * s, q - p) == z, 'geometry.py: F(const * s, q - p) == z')
            pp,qq,ss=coeff(w+w[1:])
            kappa=F((qq-pp)*z-const*ss,2*p*q)
            require(kappa == F(zn - z, 2 * prime), 'geometry.py: kappa == F(zn - z, 2 * prime)')
            require(kappa.denominator == 1, 'geometry.py: kappa.denominator == 1')
            raw.append(str(kappa))
        require(sum(map(F, raw)) == 0, 'geometry.py: sum(map(F, raw)) == 0')
        out.append(dict(multiplier=prime,offset=const,Z=list(values),
                        raw_coordinates=raw))
    return out


def finite_grouped_word():
    """An expanded exact control checks the geometry and factor-seven rule.

    This 1020-letter word does NOT meet H=2^18. It is a first test of the
    formulas, not a claimed numerical instance of the existence theorem.
    """
    word = tuple(map(int,json.loads((ASSETS / 'word_witnesses.json').read_text())['grouped_word']))
    require(len(word) == 1020 and sum(word) == 696, 'retained grouped-word counts')
    require(all(sum(word[10*i:10*(i+1)]) == (7 if i < 84 else 6)
                for i in range(102)), 'retained block composition')
    sy=System(422,156,K)
    p,q,s=compose(word,sy)
    require(F(1,2) < F(p,q) < 1, 'positive almost-closing finite word')
    d=q-p
    require(d % 7 == 0 and s % 7 != 0 and K % 7 != 0, 'retained denominator seven')
    numerator=K*s
    start=numerator
    for i,bit in enumerate(word):
        block=i//10
        dist=min(block,102-block)
        require(64 * numerator > start * 2 ** (dist // 16), 'geometry.py: 64 * numerator > start * 2 ** (dist // 16)')
        exponent=422+bit
        require((numerator & -numerator).bit_length() - 1 == exponent, 'geometry.py: (numerator & -numerator).bit_length() - 1 == exponent')
        numerator=3**(266+bit)*(numerator>>exponent)+K*d
    require(numerator == start, 'geometry.py: numerator == start')
    return dict(m=1020,n=696,blocks7=84,blocks6=18,
                all_phase_geometry=True,denominator_divisible_by_7=True,
                meets_asymptotic_H=False,word=''.join(map(str,word)))


def sharper_difference_first_test():
    """The exact difference criterion is strictly stronger for one pair.

    Complete word B^6000 A^6000, actual K or K/5. Prove existence of the
    first descending crossing of the radius-zero A modulus by exact bounds.
    No expansion of the word's five-million-bit fixed point is needed.
    """
    require(F(24, 25) ** 128 < F(1, 100), 'geometry.py: F(24, 25) ** 128 < F(1, 100)')
    require(F(9, 8) ** 6 > 2, 'geometry.py: F(9, 8) ** 6 > 2')
    require(ALPHA > F(1, 2), 'geometry.py: ALPHA > F(1, 2)')
    mm=2*A*B
    rows=[]
    for const in (K,K//5):
        ca=F(const,1-ALPHA)
        db=F(const,BETA-1)
        require(ca < 5 * const and db < 8 * const, 'geometry.py: ca < 5 * const and db < 8 * const')
        require((5 * const + F(8 * const, 100)) / F(99, 100) < 6 * const, 'geometry.py: (5 * const + F(8 * const, 100)) / F(99, 100) < 6 * const')
        require(24 * const < mm, 'geometry.py: 24 * const < mm')
        require(const * 2 ** 1000 > mm, 'geometry.py: const * 2 ** 1000 > mm')
        # R=(alpha beta)^6000 <1/100; cA<z0<6K; peak>K 2^1000.
        # At the first A crossing z>=M>z', we have z'<M, z<M/alpha,
        # 0<z-z'<(1-alpha)*M/alpha<M, and z'>M/2>z0.
        require((1 - ALPHA) / ALPHA < 1, 'geometry.py: (1 - ALPHA) / ALPHA < 1')
        rows.append(dict(offset=str(const),word='B^6000 A^6000',
                         complete_period=12000,context='A (p=0,f=1)',
                         modulus=str(mm),crossing_pair='z>=M>z_next>M/2',
                         difference='0<z-z_next<M',
                         maximum_height_test_fails_at_this_pair=True,
                         exact_bounds_only=True))
    return rows


def unbounded_relative_difference_first_test():
    """Verify the compressed count witness without expanding its word."""
    from .arithmetic import log_bounds

    witness = json.loads((ASSETS / 'word_witnesses.json').read_text())['relative_difference']
    h = int(witness['height_factor'])
    p,q = int(witness['convergent_p']),int(witness['convergent_q'])
    scale = int(witness['repeat_scaling'])
    t,n = int(witness['t']),int(witness['n'])
    require(h == 2**64 and scale == 75, 'relative-height witness parameters')
    require(t == scale*(p-q) and n == scale*(422*q-266*p), 'scaled complete word counts')
    require(0 < n < t and t >= h, 'mechanical-word count domain')
    l2,u2=log_bounds(3,512)
    l3,u3=log_bounds(2,512)
    elo,ehi=156*scale*(p-q*u3/l2),156*scale*(p-q*l3/u2)
    require(F(1,16*h) <= elo < ehi <= F(1,8*h), 'certified contraction interval')
    require(elo == F(int(witness['epsilon_lower_num']),int(witness['epsilon_lower_den']))
            and ehi == F(int(witness['epsilon_upper_num']),int(witness['epsilon_upper_den'])),
            'retained directed interval')
    exponent=422*t+n
    run=6*(exponent+(2*A).bit_length()+h.bit_length()+4)
    repeats=16*h*(run+6)
    require(run == int(witness['B_run']) and repeats == int(witness['V_repetitions']),
            'whole word recipe')
    require(run+repeats*t == int(witness['complete_length']), 'whole period length')
    require(run > 2*t and elo*repeats >= run+6, 'unique marker and full contraction')
    for const in (K,K//5):
        require((8*192*const*t*h).bit_length() < exponent, 'fixed point below one eighth modulus')
    return witness


def matching_probability_checks():
    """Finite independent check of the overlap counting used in the proof.

    Fixed-weight blocks, disjoint and overlapping cyclic windows. Tiny block
    lengths make complete enumeration feasible. The symbolic probability
    bounds used for block length ten are proved in the report.
    """
    tested = 0
    # In an interval of length L+t, equality of L-windows at distance t<L
    # is exactly periodicity of that interval with period t.
    for ell in range(1,7):
        for shift in range(1,ell):
            count = sum(w[:ell] == w[shift:shift+ell]
                        for w in product((0,1),repeat=ell+shift))
            require(count == 2 ** shift, 'geometry.py: count == 2 ** shift')
            tested += 1
    # Every actual matching event retains its original two phases; no lifts.
    # Compare exact empirical probabilities with independent-full-block bounds.
    blocks=list(words_of_weight(4,2))
    population=[sum(parts,()) for parts in product(blocks,repeat=3)]
    disjoint=overlapping=0
    for ell in range(1,7):
        for i in range(12):
            for j in range(i+1,12):
                shift=min(j-i,12-(j-i))
                actual=F(sum(tuple(w[(i+k)%12] for k in range(ell)) ==
                             tuple(w[(j+k)%12] for k in range(ell))
                             for w in population),len(population))
                if shift>=ell:
                    n_full=max(0,ell//4-1)
                    bound=F(1,len(blocks)**n_full)
                    disjoint+=1
                else:
                    n_full=max(0,(ell+shift)//4-1)
                    bound=F(2**shift,len(blocks)**n_full)
                    overlapping+=1
                require(actual <= bound, 'geometry.py: actual <= bound')
    return dict(periodicity_pattern_counts=tested,
                exact_disjoint_event_checks=disjoint,
                exact_overlap_event_checks=overlapping)
