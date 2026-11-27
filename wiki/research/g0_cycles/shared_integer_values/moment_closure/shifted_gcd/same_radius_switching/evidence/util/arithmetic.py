"""Exact divisor, content, reference and compressed-word controls."""

from .checks import require
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from pathlib import Path
import json

from .contexts import System, K, compatible, rot, v2

ASSETS = Path(__file__).resolve().parents[1] / "assets"
A, B = 3**266, 2**422
PRIMES = [5, 6216499, 31742239, 524456430503,
          6408421865359068799, 467988568282604820990373]
ORDERS = [2, 3108249, 10580746, 262228215251,
          6408421865359068798, 467988568282604820990372]
LOGS = [0, 2957807, 6409790, 65181273403,
        6301610982021222884, 129131311012696368265394]


def data(word, system):
    p, q, s = 1, 1, 0
    for bit in word:
        aa, bb = 3**system.r(bit), 2**system.s(bit)
        s = aa*s + bb*q
        p *= aa
        q *= bb
    return p, q, s


def raw_d(word, system):
    p, q, _ = data(word, system)
    return q-p


def log_bounds(d, bits):
    scale = 1 << bits
    lower, terms, power = 0, 0, d
    while True:
        lower += 2*scale // ((2*terms+1)*power)
        terms += 1
        power *= d*d
        if 2*scale*d*d < (2*terms+1)*power*(d*d-1):
            break
    return F(lower, scale), F(lower+terms+1, scale)


def prime_constraints():
    """Replay retained prime certificates and exact near-critical counts."""
    from math import prod

    saved = json.loads((ASSETS / 'arithmetic_witnesses.json').read_text())['prime_constraints']
    certificates = saved['primality_certificates']
    verified = {2}

    def certify_prime(prime):
        if prime in verified:
            return
        certificate = certificates[str(prime)]
        factors = {int(q): int(e) for q, e in certificate['factors'].items()}
        require(all(q >= 2 and e > 0 for q, e in factors.items()), 'prime factor domain')
        require(prod(q**e for q, e in factors.items()) == prime-1, 'complete factorization of p-1')
        for q in factors:
            require(q < prime, 'primality recursion decreases')
            certify_prime(q)
        witness = certificate['witness']
        require(pow(witness, prime-1, prime) == 1, 'Fermat witness')
        require(all(gcd(pow(witness, (prime-1)//q, prime)-1, prime) == 1
                    for q in factors), 'Lucas primality certificate')
        verified.add(prime)

    require(prod(PRIMES) == K and len(set(PRIMES)) == len(PRIMES), 'squarefree factorization of K')
    modulus = 1
    rows = []
    for ell, order, logarithm in zip(PRIMES, ORDERS, LOGS):
        certify_prime(ell)
        factors = [int(q) for q in certificates[str(ell)]['factors'] if order % int(q) == 0]
        require((ell-1) % order == 0, 'order divides ell-1')
        alpha = pow(3,266,ell)*pow(2,-422,ell) % ell
        ratio = 3*pow(2,-1,ell) % ell
        require(pow(ratio,order,ell) == 1, 'order upper bound')
        require(all(pow(ratio,order//q,ell) != 1 for q in factors), 'exact order')
        require(pow(ratio,logarithm,ell) == alpha, 'discrete logarithm identity')
        for m in range(1,31):
            for n in range(m+1):
                divisor = (pow(2,422*m+n,ell)-pow(3,266*m+n,ell)) % ell
                require((divisor == 0) == ((logarithm*m+n) % order == 0), 'count congruence')
        rows.append(dict(ell=str(ell),c=str(logarithm),h=str(order)))
        modulus = lcm(modulus,order)
    require(rows == saved['constraints'] and modulus == int(saved['L']), 'retained constraint table')
    counts = saved['near_critical_counts']
    m,n = int(counts['m']),int(counts['n'])
    require(0 < n < m and m % modulus == n % modulus == 0, 'retained count domain')
    e,t = 422*m+n,266*m+n
    l2,u2 = log_bounds(3,7000)
    l3,u3 = log_bounds(2,7000)
    lower,upper = e-t*(u3/l2),e-t*(l3/u2)
    bound = F(3*K*B,2*A)*F(256,(A*B)**3*(A*B-4))
    require(0 < lower < upper < bound/2**40, 'directed logarithm count certificate')
    require(lower == F(int(counts['lower_error_num']),int(counts['lower_error_den']))
            and upper == F(int(counts['upper_error_num']),int(counts['upper_error_den'])),
            'retained exact error interval')
    require(m.bit_length() == 3615 and n.bit_length() == 3614, 'count witness sizes')
    for ell,c,h in zip(PRIMES,LOGS,ORDERS):
        require((c*m+n) % h == 0 and (pow(2,e,ell)-pow(3,t,ell)) % ell == 0,
                'all six constraints at the retained counts')
    return dict(constraints=rows,primality_certificates=certificates,L=str(modulus),
                L_bits=modulus.bit_length(),near_critical_counts=counts)


def adjacent_separation():
    """Both switched wrap denominators are coprime; rational relaxation fails."""
    sy = System(422,156,K)
    pairs = 0
    for j in range(1,4):
        for context in product((0,1), repeat=2*j+1):
            x = 1-context[0]
            nxt = context[1:]+(x,)
            v = context[j:]+context[:j]
            vp = nxt[j:]+nxt[:j]
            require(compatible(context, v) and compatible(nxt, vp), 'arithmetic.py: compatible(context, v) and compatible(nxt, vp)')
            d,dp = raw_d(v,sy),raw_d(vp,sy)
            require(gcd(d, dp) == 1, 'arithmetic.py: gcd(d, dp) == 1')
            require(gcd(sy.fixed(v)[2].denominator, sy.fixed(vp)[2].denominator) == 1, 'arithmetic.py: gcd(sy.fixed(v)[2].denominator, sy.fixed(vp)[2].denominator) == 1')
            pairs += 1

    controls = []
    for word in ((0,1),(0,1,1),(0,0,0,1,1),(0,0,1,1,0,1,1)):
        m = len(word)
        z = sy.fixed(word)[2]
        require(z > 0 and z.denominator > 1, 'arithmetic.py: z > 0 and z.denominator > 1')
        q = z.denominator
        for i in range(m):
            wi = rot(word,i)
            j = m-1
            context = tuple(wi[l%m] for l in range(-j,j+1))
            x = wi[(j+1)%m]
            if x == context[0]:
                continue
            nxt = context[1:]+(x,)
            v,vp = context[j:]+context[:j],nxt[j:]+nxt[:j]
            zz,zzp = sy.fixed(wi)[2],sy.fixed(rot(wi,1))[2]
            zr,zrp = sy.fixed(v)[2],sy.fixed(vp)[2]
            _,mm = sy.context(context)
            _,mmp = sy.context(nxt)
            kk = (zr.denominator*zz-zr.numerator)/mm
            kkp = (zrp.denominator*zzp-zrp.numerator)/mmp
            require(kk.denominator == q // gcd(q, zr.denominator), 'arithmetic.py: kk.denominator == q // gcd(q, zr.denominator)')
            require(kkp.denominator == q // gcd(q, zrp.denominator), 'arithmetic.py: kkp.denominator == q // gcd(q, zrp.denominator)')
            require(lcm(kk.denominator, kkp.denominator) == q, 'arithmetic.py: lcm(kk.denominator, kkp.denominator) == q')
            require(kk.denominator > 1 or kkp.denominator > 1, 'arithmetic.py: kk.denominator > 1 or kkp.denominator > 1')
            controls.append(dict(word=''.join(map(str,word)),phase=i,
                                 q_bits=q.bit_length(),
                                 coordinate_denominator_bits=[kk.denominator.bit_length(),
                                                              kkp.denominator.bit_length()]))
    return dict(coprime_context_pairs=pairs, rational_controls=controls)


def large_reference_defect():
    """An actual zero edge with changed K and an unbounded reference defect.

    Bounds certify the compressed reference without building its huge fixed
    numerator. This tests the phrase 'archimedean-tiny' for arbitrary refs.
    """
    p,q=3*A*A,2*B*B
    d,s=q-p,B*(3*A+2*B)
    mm=2*p*q
    kp=-(1<<422)*mm*pow(s,-1,d)%d
    if kp%2==0:
        kp+=d
    saved = json.loads((ASSETS / 'arithmetic_witnesses.json').read_text())['reference_defect']
    require(kp == int(saved['changed_K']), 'retained changed-offset witness')
    kp = int(saved['changed_K'])
    sy=System(422,156,kp)
    context=(1,0,1)
    new_context=(0,1,0)
    rho,old_mod=sy.context(context)
    rhop,new_mod=sy.context(new_context)
    require(sy.step(rho, 0) == rhop, 'arithmetic.py: sy.step(rho, 0) == rhop')
    end=rho
    for bit in (0,1,0):
        end=sy.step(end,bit)
    # V=0,1,1,0^N,1^N: same source context, next V letter is 1, while
    # the actual appended letter is 0. V'=(1,0,0) is the next wrap ref.
    n=12000
    require(F(24, 25) ** 4 * F(144, 125) < 1, 'arithmetic.py: F(24, 25) ** 4 * F(144, 125) < 1')
    require(F(9, 8) ** 6 > 2, 'arithmetic.py: F(9, 8) ** 6 > 2')
    zp=sy.fixed((1,0,0))[2]
    require(0 < zp < 20 * kp, 'arithmetic.py: 0 < zp < 20 * kp')
    # Positive closure: alpha^(N+1) beta^(N+2)<1. At phase zero
    # the preceding N B maps give zeta >= K beta^(N-1).
    lower=(F(3,4)*kp*2**((n-1)//6)-zp)/new_mod
    require(lower > 2 ** 1000, 'arithmetic.py: lower > 2 ** 1000')
    return dict(changed_K=str(kp),source_context=list(context),
                destination_context=list(new_context),carry=0,
                reference_recipe='0,1,1,0^12000,1^12000',
                new_reference=[1,0,0],defect_lower_bound='>2^1000',
                exact_bounds_only=True)


def small_offset_test():
    """First test of a possible least-offset floor, including native controls.

    This is a hypothesis test, not a proof from sampled minima.
    """
    results = []
    for s0,r0,depth in [(2,1,14),(5,3,14),(8,5,12),(10,6,12),
                        (13,8,12),(16,10,12),(422,266,10)]:
        aa,bb = 3**r0,2**s0
        sy = System(s0,s0-r0,1)
        floor = min(bb-aa,3*aa-2*bb)
        require(floor > 0, 'arithmetic.py: floor > 0')
        minimum, witness, tested = None,None,0
        def walk(word,p,q,s,ones):
            nonlocal minimum,witness,tested
            if ones and len(word)>ones and q>p:
                den = (q-p)//gcd(q-p,s)
                tested += 1
                if minimum is None or den < minimum:
                    minimum,witness = den,word
            if len(word) == depth:
                return
            for bit in (0,1):
                a0,b0 = aa*3**bit,bb*2**bit
                walk(word+(bit,),p*a0,q*b0,a0*s+b0*q,ones+bit)
        walk((),1,1,0,0)
        require(minimum is not None, 'arithmetic.py: minimum is not None')
        require(minimum >= floor, 'finite small-offset bound')
        expected = {(2,1):30183,(5,3):8674,(8,5):50,(10,6):8109,
                    (13,8):5182,(16,10):522,(422,266):1727}
        require(tested == expected[(s0,r0)], 'finite mixed positive-word coverage')
        results.append(dict(s0=s0,r0=r0,max_length=depth,
                            floor=str(floor),smallest_mixed_denominator=str(minimum),
                            word=''.join(map(str,witness)),tested=tested,
                            passes=minimum >= floor))
    return results


def denominator_repairs():
    """Test two tempting proofs of the minimum-offset conjecture."""
    # Merely retaining odd coprime a,b is insufficient. This is explicitly
    # outside a=3^266 and outside the actual alpha interval.
    a,b,delta=209,256,29
    z0,z1=291584,238080
    require(a * z0 // b + delta == z1 and a * z0 % b == 0, 'arithmetic.py: a * z0 // b + delta == z1 and a * z0 % b == 0')
    require(3 * a * z1 // (2 * b) + delta == z0 and 3 * a * z1 % (2 * b) == 0, 'arithmetic.py: 3 * a * z1 // (2 * b) + delta == z0 and 3 * a * z1 % (2 * b) == 0')
    require(v2(z0) == 8 and v2(z1) == 9, 'arithmetic.py: v2(z0) == 8 and v2(z1) == 9')
    require(delta < min(b - a, 3 * a - 2 * b), 'arithmetic.py: delta < min(b - a, 3 * a - 2 * b)')
    fixed=System(422,156,B-A)
    require(fixed.step(B, 0) == B, 'arithmetic.py: fixed.step(B, 0) == B')
    for radius in (0,1,3,4):
        require(fixed.context((0,) * (2 * radius + 1))[0] == B, 'arithmetic.py: fixed.context((0,) * (2 * radius + 1))[0] == B')
    # One-letter deletion cannot be an unrestricted denominator induction:
    # use the exact physical AB/BA two-schedule transport, not independent
    # coefficient choices.
    sy=System(422,156,1)
    word=tuple(bit for j in range(15)
               for block in ((0,1) if j%3==0 else (1,0),
                             (0,1) if j%5==0 else (1,0))
               for bit in block)
    require(''.join(map(str,word)) == json.loads((ASSETS / 'arithmetic_witnesses.json').read_text())['deletion_word'], 'retained deletion word')
    require(len(word) == 60, 'arithmetic.py: len(word) == 60')
    require(all((word != word[:d] * (60 // d) for d in range(1, 60) if 60 % d == 0)), 'arithmetic.py: all((word != word[:d] * (60 // d) for d in range(1, 60) if 60 % d == 0))')
    p,q,s=data(word,sy)
    require(q > p, 'arithmetic.py: q > p')
    original=(q-p)//gcd(q-p,s)
    changed=[]
    for i in range(60):
        wd=word[:i]+word[i+1:]
        pp,qq,ss=data(wd,sy)
        require(qq > pp, 'arithmetic.py: qq > pp')
        den=(qq-pp)//gcd(qq-pp,ss)
        changed.append(den)
        require(den > original, 'arithmetic.py: den > original')
    z=F(K*s,q-p)
    zstart=z
    for bit in word:
        require(0 < z < 67 * K < B, 'arithmetic.py: 0 < z < 67 * K < B')
        z=sy.slope(bit)*z+K
    require(z == zstart, 'arithmetic.py: z == zstart')
    return dict(relaxed_offset_counterexample=dict(a=a,b=b,K=delta,
                 cycle=[z0,z1],floor=min(b-a,3*a-2*b)),
                same_exponents_changed_K_fixed_point=dict(
                    K='2^422-3^266',Z='2^422',checked_radii=[0,1,3,4]),
                deletion_counterexample=dict(word=''.join(map(str,word)),
                 old_denominator_bits=original.bit_length(),
                 minimum_deleted_denominator_bits=min(changed).bit_length(),
                 maximum_deleted_denominator_bits=max(changed).bit_length(),
                 all_60_deletions_increase=True,
                 actual_K_phases_below_ordinary_floor=True))


def native_controls():
    rows=[]
    for base,offset,odd_cycle in [(3,-1,(5,7)),(5,1,(13,33,83)),(5,1,(17,43,27))]:
        zz=tuple(base*x+offset for x in odd_cycle)
        ss=tuple(v2(x) for x in zz)
        require(all((base * (zz[i] // 2 ** ss[i]) + offset == zz[(i + 1) % len(zz)] for i in range(len(zz)))), 'arithmetic.py: all((base * (zz[i] // 2 ** ss[i]) + offset == zz[(i + 1) % len(zz)] for i in range(len(zz))))')
        # These are conjugate native cycles of Z -> base*odd(Z)+offset.
        # Reconstruct both complete contexts independently.
        m=len(zz); j=m-1
        for i in range(m):
            ww=tuple(ss[(i+t)%m] for t in range(-j,j+1))
            r2,exp=1<<ww[-1],ww[-1]+1
            for s in reversed(ww[j:-1]):
                r2=((r2-offset)*pow(base,-1,1<<exp)%(1<<exp))<<s
                exp+=s
            r3,mod3=offset%base,base
            for s in ww[:j]:
                mod3*=base
                r3=(offset+base*r3*pow(2,-s,mod3))%mod3
            mm2=1<<exp
            rho=r2+mm2*((r3-r2)*pow(mm2,-1,mod3)%mod3)
            require(rho == zz[i], 'arithmetic.py: rho == zz[i]')
        rows.append(dict(base=base,offset=offset,odd_cycle=odd_cycle,
                         transformed_cycle=zz,exponents=ss,zero_source_radius=j))
    return rows


def repetition_supplier(counts):
    """Compressed minimum-phase control for the proposed square-forcing link.

    The value's denominator is NOT claimed to be one. Counts and all slope
    inequalities are exact; no enormous word or power is materialized.
    """
    m,n = int(counts['m']),int(counts['n'])
    zeros = m-n
    # The qualified upper bound uses log2(m)<m.bit_length(). A nonperiodic
    # square at the minimum with root >= threshold would violate the safe
    # short-square payment combined with the separately qualified height input.
    height = 353+15*m.bit_length()
    threshold = (height-421+420)//421
    # A unique B^5 A marker leaves only the root-one and root-two squares
    # at the minimum, for every period in this construction.
    run = 5
    k = 20
    # H is the concatenation of all k-bit label words, encoded by
    # 0 -> BBA and 1 -> BBBA. This definition is a complete finite object.
    hz = k*2**k
    hn = 5*k*2**(k-1)
    hlength = hz+hn
    threes = n-2*zeros-run+2-hn+2*hz
    twos = zeros-1-hz-threes
    buffer = 16*(hlength+1)
    require(threes > buffer > 0 and twos > 0 and (run > 3), 'arithmetic.py: threes > buffer > 0 and twos > 0 and (run > 3)')
    require(1 + hz + threes + twos == zeros, 'arithmetic.py: 1 + hz + threes + twos == zeros')
    require(run + hn + 3 * threes + 2 * twos == n, 'arithmetic.py: run + hn + 3 * threes + 2 * twos == n')
    alpha,beta = F(A,B),F(3*A,2*B)
    contracting,expanding = alpha*beta**2,alpha*beta**3
    require(F(3, 4) < alpha < 1 < beta, 'arithmetic.py: F(3, 4) < alpha < 1 < beta')
    require(contracting < 1 and expanding > 1, 'arithmetic.py: contracting < 1 and expanding > 1')
    require(expanding ** 16 > 2, 'arithmetic.py: expanding ** 16 > 2')
    require(contracting ** 128 < F(1, 2), 'arithmetic.py: contracting ** 128 < F(1, 2)')
    error_hi=F(int(counts['upper_error_num']),int(counts['upper_error_den']))
    require(0 < error_hi < F(1, 128), 'arithmetic.py: 0 < error_hi < F(1, 128)')
    require(K * m < 2 ** height, 'arithmetic.py: K * m < 2 ** height')
    # Directly check the finite portion needed by the unique-marker proof.
    head = '1'*run+'0'+('1110'*run)
    require(all((head[:t] != head[t:2 * t] for t in range(3, run + 1))), 'arithmetic.py: all((head[:t] != head[t:2 * t] for t in range(3, run + 1)))')
    # Every longer candidate with root length less than m would require a
    # second occurrence of B^run A. The remainder has only BBA and BBBA.
    require(2 ** k > 3334 * (4 * k), 'arithmetic.py: 2 ** k > 3334 * (4 * k)')
    require(error_hi < F(1, 2 ** 3175), 'arithmetic.py: error_hi < F(1, 2 ** 3175)')
    # The repaired all-phase payment rejects this control at the final long
    # (BBA)-run. Prefix multipliers exceed one, so S/Q <= m and the certified
    # logarithm interval gives z_min < 3 K m / error_lo, unconditionally.
    error_lo=F(int(counts['lower_error_num']),int(counts['lower_error_den']))
    control_upper=(3*K*m/error_lo).__ceil__()
    control_height=control_upper.bit_length()
    copies=max(1,(control_height-421+1260)//1261)
    require(contracting > F(1, 2), 'arithmetic.py: contracting > F(1, 2)')
    require(twos > 2 * copies, 'arithmetic.py: twos > 2 * copies')
    require(K * (3 * copies) < 2 ** (control_height + 2 * copies), 'arithmetic.py: K * (3 * copies) < 2 ** (control_height + 2 * copies)')
    require(422 + 1263 * copies >= control_height + 2 * copies + 1, 'arithmetic.py: 422 + 1263 * copies >= control_height + 2 * copies + 1')
    # Prefix-free decoding checks (the arbitrary-k proof is the same).
    encodings=[''.join('1110' if bit else '110' for bit in w)
               for w in product((0,1),repeat=10)]
    require(len(set(encodings)) == 2 ** 10, 'arithmetic.py: len(set(encodings)) == 2 ** 10')
    require(all((len(s) <= 40 for s in encodings)), 'arithmetic.py: all((len(s) <= 40 for s in encodings))')
    return dict(m_bits=m.bit_length(),n_bits=n.bit_length(),
                conditional_height_ceiling=height,
                forbidden_root_threshold=threshold,unique_B_run=run,
                code_label_length=k,complexity_length=4*k,
                complexity_lower_bound=2**k,H_length=hlength,
                positive_buffer_blocks=buffer,
                maximum_proper_initial_square_root=2,
                unconditional_control_height_ceiling=control_height,
                all_phase_repair_square_root=3*copies,
                B3A_blocks=str(threes),B2A_blocks=str(twos),
                word_recipe='B^R A (B^3 A)^buffer H (B^3 A)^(N3-buffer) (B^2 A)^N2',
                standing='Positive rational minimum-phase control; nonordinary by the repaired all-phase payment')
