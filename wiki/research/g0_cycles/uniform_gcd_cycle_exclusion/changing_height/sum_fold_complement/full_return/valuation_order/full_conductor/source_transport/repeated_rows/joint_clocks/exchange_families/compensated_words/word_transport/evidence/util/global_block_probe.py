"""Exact global two-block conductor tests; no assertion of a forcing-one source.

The complete target may break the repetition of the normalized sum.  All
arithmetic uses complete words and the unchanged original forcing.  Small
complete searches distinguish free numerator congruences from realizable
positive exponent/flag words.  All arithmetic is exact.
"""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from pathlib import Path
import json
import random
import sys

OWNER = Path(__file__).resolve().parents[3] / 'evidence'
sys.path.insert(0, str(OWNER / 'util'))
from core import (compositions, initial_pair, literal_word, need, numerator,
                  ordinary_source, period, rational_source, signed_num)

HERE = Path(__file__).resolve().parents[1] / 'output'


def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]


def gaussian_basis(q, X, Y, sign):
    """Short exact basis of sign*Y*a+X*b == 0 modulo odd q."""
    r = -sign * X * pow(Y, -1, q) % q if q > 1 else 0
    a, b = (q, 0), (r, 1)
    while True:
        if dot(b, b) < dot(a, a):
            a, b = b, a
        mu = (2 * dot(a, b) + dot(a, a)) // (2 * dot(a, a))
        if not mu:
            break
        b = (b[0] - mu * a[0], b[1] - mu * a[1])
    need(dot(a, a) == q, 'Gaussian ideal shortest norm is q')
    b = (-a[1], a[0])
    need(abs(a[0]*b[1]-a[1]*b[0]) == q, 'exact determinant')
    for u, v in (a, b):
        need((sign*Y*u+X*v) % q == 0, 'both basis elements in the kernel')
    return a, b


def decode_unsigned(R, n, total, p=3):
    """Invert the unsigned word numerator with the full length and total."""
    out = []
    remaining = total
    for length in range(n, 1, -1):
        z = R - p ** (length-1)
        if z <= 0:
            return None
        exponent = (z & -z).bit_length() - 1
        if exponent < 1 or exponent > remaining-length+1:
            return None
        out.append(exponent)
        remaining -= exponent
        R = z >> exponent
    if R != 1 or remaining < 1:
        return None
    out.append(remaining)
    return tuple(out)


def audit_random(trials=1200):
    rng = random.Random(2371)
    tested = norm_hits = unsigned_hits = 0
    for _ in range(trials):
        n = rng.randrange(2, 7)
        b = rng.randrange(2*n, 3*n+1)
        H = rng.randrange(1, 4)
        words = list(compositions(b, n))
        old = rng.choice(words)
        targets = [rng.choice(words), rng.choice(words)]
        eps2 = rng.choice([-1, 1])
        fs = []
        for parity in (-eps2, eps2, -eps2, eps2):
            # For the algebra only all flags are permitted, including those
            # not allowed by H; full-source tests below enforce that guard.
            f = {j for j in range(n-1) if rng.randrange(2)}
            if (-1)**len(f) != parity:
                f.add(n-1)
            fs.append(f)
        X, Y = 1 << b, 3**n
        D, M, B = X*X-Y*Y, X*X+Y*Y, 1 << H
        qminus = (X-Y)//gcd(X-Y, B+1)
        qplus = (X+Y)//gcd(X+Y, B+1)
        qM = M//gcd(M, B-1)
        ps = [numerator(targets[j])-numerator(old) for j in range(2)]
        js = [signed_num(targets[j], fs[j+2])-signed_num(old, fs[j])
              for j in range(2)]
        full_old_flags = fs[0] | {n+j for j in fs[1]}
        full_new_flags = fs[2] | {n+j for j in fs[3]}
        need(numerator(targets[0]+targets[1])-numerator(old*2)
             == Y*ps[0]+X*ps[1], 'full unsigned two-block identity')
        need(signed_num(targets[0]+targets[1], full_new_flags)
             - signed_num(old*2, full_old_flags) == eps2*Y*js[0]+X*js[1],
             'full signed two-block identity')
        full_u = (Y*ps[0]+X*ps[1]) % (qminus*qplus) == 0
        split_u = ((ps[0]+ps[1]) % qminus == 0 and
                   (ps[0]-ps[1]) % qplus == 0)
        need(full_u == split_u, 'complete unsigned CRT equivalence')
        unsigned_hits += full_u
        if (eps2*Y*js[0]+X*js[1]) % qM == 0:
            norm_hits += 1
            need((js[0]**2+js[1]**2) % qM == 0, 'norm divisibility')
            if js != [0, 0]:
                need(js[0]**2+js[1]**2 >= 4*qM, 'even-increment norm floor')
        gaussian_basis(qM, X, Y, eps2)
        for w in [old]+targets:
            need(decode_unsigned(numerator(w), n, b) == tuple(w), 'exact word decoding')
        tested += 1
    return dict(tested=tested, unsigned_hits=unsigned_hits, signed_hits=norm_hits)


def full_target(H, left, right, flags1, flags2, f):
    n = len(left)
    word = list(left)+list(right)
    flags = set(flags1) | {n+j for j in flags2}
    S, W, ell, sigma = initial_pair(H, word, flags)
    if (f*ell).denominator != 1 or (f*sigma).denominator != 1:
        return None
    pairs, sums, diffs = rational_source(H, word, flags, f=f)
    need(all(x.denominator == 1 and x.numerator % 2 == 1
             for pair in pairs for x in pair), 'every actual inverse phase')
    literal = literal_word(H, word, flags)
    # Check the physical forward equations independently of the paired grid.
    states = []
    side = 0
    for i, pair in enumerate(pairs):
        states.append(pair[side])
        side ^= i in flags
    side = 1
    for i, pair in enumerate(pairs):
        states.append(pair[side])
        side ^= i in flags
    for i, exponent in enumerate(literal):
        need(3*states[i]+f == (1 << exponent)*states[(i+1)%len(states)],
             'complete literal trajectory')
    return dict(period=period(literal), maximum=int(max(states)),
                minimum=int(min(states)))


def block_catalog(H, n, b, parity):
    out = []
    for word in compositions(b, n):
        hi = [i for i, a in enumerate(word) if a > H]
        for size in range(len(hi)+1):
            if (-1)**size != parity:
                continue
            for flags in combinations(hi, size):
                out.append((tuple(word), flags, numerator(word), signed_num(word, set(flags))))
    return out


def exhaustive(H, gamma, flags):
    old = ordinary_source(H, gamma, set(flags))
    n, b, f = len(gamma), sum(gamma), old['f']
    B, X, Y = 1 << H, 1 << b, 3**n
    eps2 = (-1)**sum(j >= n for j in flags)
    qm = (X-Y)//gcd(X-Y, f*(B+1))
    qp = (X+Y)//gcd(X+Y, f*(B+1))
    q = (X*X+Y*Y)//gcd(X*X+Y*Y, f*(B-1))
    P = numerator(gamma)
    J1 = signed_num(gamma, {j for j in flags if j < n})
    J2 = signed_num(gamma, {j-n for j in flags if j >= n})
    L = block_catalog(H, n, b, -eps2)
    R = block_catalog(H, n, b, eps2)
    buckets = {}
    for word, fs, P2, J in R:
        key = (P2 % qm, P2 % qp, J % q)
        buckets.setdefault(key, []).append((word, fs, P2, J))
    counts = dict(left=len(L), right=len(R), joint=0, descent=0,
                  broken_repetition=0, broken_repetition_descent=0)
    best = None
    for w1, fs1, P1, K1 in L:
        # Source integral: require the entire new unsigned and signed numerators vanish.
        key = (-P1 % qm, P1 % qp,
               -eps2*Y*K1*pow(X, -1, q) % q if q > 1 else 0)
        for w2, fs2, P2, K2 in buckets.get(key, []):
            target = full_target(H, w1, w2, fs1, fs2, f)
            need(target is not None, 'exact CRT is sufficient for the whole source')
            counts['joint'] += 1
            different = w1 != w2
            counts['broken_repetition'] += different
            lower = (target['period'], target['maximum']) < (old['period'], old['maximum'])
            counts['descent'] += lower
            counts['broken_repetition_descent'] += lower and different
            if different and lower and (best is None or
                (target['period'], target['maximum']) < (best['period'], best['maximum'])):
                best = dict(left=w1, right=w2, flags1=fs1, flags2=fs2, **target)
    basis = gaussian_basis(q, X, Y, eps2)
    small_kernel_tests = []
    for direction in basis:
        dj = [2*direction[0], 2*direction[1]]
        # Take zero unsigned increments: both unsigned conductors pass,
        # and unsigned injectivity forces both old exponent words exactly.
        signed_options = []
        for parity in [-eps2, eps2]:
            signed_options.append({signed_num(gamma, set(fs))
                for size in range(n+1) if (-1)**size == parity
                for fs in combinations([j for j,a in enumerate(gamma) if a>H], size)})
        realizable = J1+dj[0] in signed_options[0] and J2+dj[1] in signed_options[1]
        need((eps2*Y*dj[0]+X*dj[1]) % q == 0, 'free signed kernel passes')
        small_kernel_tests.append(dict(deltaJ=dj, realizable=realizable,
            in_unsigned_box=abs(J1+dj[0]) <= P and abs(J2+dj[1]) <= P))
    return dict(H=H, gamma=gamma, flags=flags, forcing=f,
                source_rank=[old['period'], old['maximum']],
                residuals=[qm, qp, q], counts=counts, best=best,
                free_kernel_tests=small_kernel_tests)


def main():
    out = {'random': audit_random(), 'global': []}
    for H, gamma, flags in [
        (3, [5,2,5], [0,3,5]),
        (3, [4,2,8], [0,3,5]),
        (3, [1,2,5,8], [2,3,6]),
    ]:
        out['global'].append(exhaustive(H, gamma, flags))
    (HERE/'global_block_probe.json').write_text(json.dumps(out, indent=2)+'\n')
    print(json.dumps(out, indent=2))
    return out


def primitive_global_test():
    """Global same-clock descent on a primitive, nonfolding 3x+59 control."""
    H, alpha, flags, f = 2, [3, 1, 1], {0}, 59
    pairs, sums, diffs = rational_source(H, alpha, flags, f=f)
    source_word = literal_word(H, alpha, flags)
    source_states = [1399, 133, 229, 373, 589, 913]
    need(source_word == [5, 1, 1, 1, 1, 1], 'original literal word')
    for i, a in enumerate(source_word):
        need(3*source_states[i]+f == (1 << a)*source_states[(i+1)%6], 'source closure')
    need(min(source_states)>f and period(alpha)==3 and period(source_word)==6,
         'primitive sum and source, all normalized source values above one')
    need(F(sums[0], f*5).denominator == 5, 'nonintegral forcing-one normalized sum')
    need(F(sums[0], 5).denominator == 5, 'sum fold nonintegral at unchanged forcing')
    need(F(diffs[0], f*3).denominator == 59, 'actual difference denominator fails height')
    N = (1 << 10)-3**6
    admissible = []
    count = 0
    for w in compositions(10, 6):
        count += 1
        if f*numerator(w) % N:
            continue
        states = [f*numerator(w[i:]+w[:i])//N for i in range(6)]
        need(all(x>0 and x%2 for x in states), 'ordinary target inverse phases')
        for i, a in enumerate(w):
            need(3*states[i]+f == (1 << a)*states[(i+1)%6], 'target closure')
        admissible.append(dict(word=w, states=states, rank=[period(w),max(states)]))
    admissible.sort(key=lambda row: (row['rank'],row['word']))
    best = admissible[0]
    need(count == 126 and len(admissible)==36 and best['rank']==[6,559],
         'exact global control domain and minimum')
    heights = [sum(best['word'][(i+j)%6] for j in range(3))-5 for i in range(6)]
    need(len(set(abs(h) for h in heights)) > 1, 'new source may leave constant height')
    out = dict(forcing=f, original_word=source_word, original_states=source_states,
               original_rank=[6,1399], sum_denominator=5, difference_denominator=59,
               height_divisor_condition=False, words=count, ordinary=len(admissible),
               best=best, target_heights=heights,
               forcing_one_rho_remainders=[numerator(source_word)%N,numerator(best['word'])%N])
    (HERE/'primitive_global_test.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
    return out


def free_kernel_counter():
    """Whole conductors plus an initial integer grid do not realize the words."""
    H, gamma, flags = 3, [5,2,5], {0,3,5}
    old = ordinary_source(H, gamma, flags)
    f, X, Y, P = old['f'], 1 << 12, 27, numerator(gamma)
    M = X*X+Y*Y
    J1, J2 = signed_num(gamma,{0}), signed_num(gamma,{0,2})
    candidate_J2 = J2-80
    K = Y*J1+X*candidate_J2
    S = F(f*9*P,X-Y)
    W = F(f*7*K,M)
    ell, sigma = (S+W)/2, (S-W)/16
    need((J1,J2,candidate_J2,P)==(-215,215,135,233), 'exact signed data')
    need(abs(J1)<=P and abs(candidate_J2)<=P, 'both signed numerators in the positive box')
    need(K % 5 == 0 and 80**2 % 5 == 0, 'complete signed and norm congruences')
    need(all(x.denominator==1 and x.numerator%2==1 and x>0
             for x in [S,W,ell,sigma]), 'initial positive odd integral grid')
    need(0 < sigma < ell < 64*sigma, 'initial positive inverse cone')
    possible = {signed_num(gamma,set(fs)) for fs in [(),(0,2)]}
    need(candidate_J2 not in possible, 'no even-parity admissible flags realize it')
    out = dict(H=H,gamma=gamma,forcing=f,P=P,J1=J1,old_J2=J2,new_J2=candidate_J2,
               complete_K=K,S=int(S),W=int(W),ell=int(ell),sigma=int(sigma),
               realizable_even_signed_numerators=sorted(possible))
    (HERE/'free_kernel_counter.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
    return out


def scope_counters():
    left, right = [1,1,5,1,3,3], [6,3,1,1,1,2]
    X, Y = 1 << 14, 3**6
    need(numerator(right)-numerator(left)==2*(X+Y), 'unsigned plus-modulus collision')
    critical_left, critical_right = [1,1,1,3,2,1,3], [3,3,1,1,1,1,2]
    need(numerator(critical_right)-numerator(critical_left)==2*((1 << 12)+3**7),
         'near-critical unsigned collision')
    a, b = [3,1,3], [3,3,1]
    need(numerator(a)==49 and numerator(b)==97 and
         signed_num(a,{0})==signed_num(b,{1})==-31,
         'signed injectivity cannot accompany exponent changes')
    for H in [3, 5, 7, 21, 37]:
        B = 1 << H
        state = 4*B*B+(B+1)//3
        need(3*state+B-1 == 2*B*(6*B+1), 'local eligible digit-block control')
    seed_union = set()
    for v in range(1, 31//3+1, 2):
        state = 31-3*v
        state //= state & -state
        while state not in seed_union:
            seed_union.add(state)
            state = 3*state+31
            state //= state & -state
    need(len(seed_union)==18 and max(seed_union)==131 and 4107 not in seed_union,
         'local digit witness is not in the exact H5 seed union')
    out = dict(plus_collision=dict(left=left,right=right,modulus=X+Y,
                                   numerators=[numerator(left),numerator(right)]),
               critical_collision=dict(left=critical_left,right=critical_right,
                   modulus=(1 << 12)+3**7,
                   numerators=[numerator(critical_left),numerator(critical_right)]),
               signed_zero=dict(left=a,right=b,flags_left=[0],flags_right=[1],
                                unsigned=[49,97],signed=-31),
               digit_control=dict(H=5,d=31,local_Y=4107,local_s=193,
                                  seed_vertices=len(seed_union),seed_max=max(seed_union)))
    (HERE/'scope_counters.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
    return out


def dense_one_copy():
    """Whole-copy replacement, unsigned conductor and necessary maximum box.

    This is NOT a search of all rank descents: a shorter primitive period
    may admit a larger maximum.  No signed candidate is accepted on the
    basis of unsigned decoding alone.
    """
    item = next(x for x in json.loads((OWNER/'assets/complete_sources.json').read_text())
                if x['name'] == 'active_sum_and_difference')
    H, gamma, flags, f = item['H'], item['gamma'], set(item['flags']), item['forcing']
    old = ordinary_source(H, gamma, flags, f)
    n, b, C = len(gamma), sum(gamma), (1 << H)+1
    X, Y = 1 << b, 3**n
    D = X*X-Y*Y
    qm = (X-Y)//gcd(X-Y, f*C)
    qp = (X+Y)//gcd(X+Y, f*C)
    modulus = qm*qp
    Rmin = 3**n-2**n
    Rmax = Rmin+((1 << (b-n))-1)*(2*3**(n-1)-2**n)
    records = []
    for cut in [0, 311, 312, 325]:
        g = gamma[cut:]+gamma[:cut]
        P = numerator(g)
        for which in [0, 1]:
            fixed, coeff = (X, Y) if which == 0 else (Y, X)
            hi = min(Rmax, (D*old['maximum']//f-fixed*P)//coeff)
            lo_k = (Rmin-P+modulus-1)//modulus
            hi_k = (hi-P)//modulus
            seen = []
            tested = 0
            for k in range(lo_k + lo_k % 2, hi_k+1, 2):
                if k == 0:
                    continue
                tested += 1
                word = decode_unsigned(P+modulus*k, n, b)
                if word is not None:
                    seen.append(dict(k=k, word=word))
            records.append(dict(cut=cut, copy=which, k_range=[lo_k, hi_k],
                                tested=tested, decoded=seen))
    out = dict(scope='necessary maximum box, unsigned conductor, entire one-copy word',
               source='active_sum_and_difference', H=H, n=n, b=b,
               residual_minus=qm, residual_plus_bits=qp.bit_length(),
               records=records)
    (HERE/'dense_one_copy.json').write_text(json.dumps(out, indent=2)+'\n')
    print(json.dumps(out, indent=2))
    return out


def dense_asymmetric():
    """A local proposal in one full copy, arbitrary compensation in the other.

    The second copy is decoded from every unsigned congruence representative
    in a necessary same-maximum box.  This tests a specified global repair,
    not unrestricted simultaneous changes of both words.
    """
    item = next(x for x in json.loads((OWNER/'assets/complete_sources.json').read_text())
                if x['name'] == 'active_sum_and_difference')
    H, gamma, flags, f = item['H'], item['gamma'], set(item['flags']), item['forcing']
    old = ordinary_source(H, gamma, flags, f)
    n, b, C = len(gamma), sum(gamma), (1 << H)+1
    X, Y = 1 << b, 3**n
    D = X*X-Y*Y
    qm = (X-Y)//gcd(X-Y, f*C)
    qp = (X+Y)//gcd(X+Y, f*C)
    Rmin = 3**n-2**n
    Rmax = Rmin+((1 << (b-n))-1)*(2*3**(n-1)-2**n)
    heightbox = D*old['maximum']//f
    positions = item['positions']
    total = sum(gamma[j] for j in positions)
    tested = proposals = repeated = 0
    decoded = []
    for values in compositions(total-H, len(positions)):
        values[-1] += H
        w = gamma.copy()
        for j, a in zip(positions, values):
            w[j] = a
        P = numerator(w)
        proposals += 1
        hi = min(Rmax, (heightbox-Y*P)//X, (heightbox-X*P)//Y)
        lower = (Rmin-P+qp-1)//qp
        upper = (hi-P)//qp
        residue = -2*P*pow(qp, -1, qm) % qm
        if residue % 2:
            residue += qm
        step = 2*qm
        start = lower+(residue-lower) % step
        for k in range(start, upper+1, step):
            if not k:
                repeated += 1
                continue
            tested += 1
            partner = decode_unsigned(P+qp*k, n, b)
            if partner is not None:
                need((P+numerator(partner)) % qm == 0 and
                     (P-numerator(partner)) % qp == 0, 'both unsigned factors')
                decoded.append(dict(values=values, k=k, partner=partner))
    out = dict(scope='455 first-copy proposals; unrestricted other word in necessary maximum box',
               proposals=proposals, tested=tested, repeated_candidates=repeated,
               asymmetric_decoded=decoded)
    (HERE/'dense_asymmetric.json').write_text(json.dumps(out, indent=2)+'\n')
    print(json.dumps(out, indent=2))
    return out


if __name__ == '__main__':
    main()
