"""Exact adversarial checks and finite first tests for the current argument.

All mathematical checks use integers/rationals, not fitted asymptotics.
Run with the node's memory wrapper. No all-H1 theorem is claimed.
"""
from fractions import Fraction as Q
from math import comb, gcd, prod
from pathlib import Path
from proof_checks import checker
OUTPUT=Path(__file__).resolve().parents[1]/"output"
OUTPUT.mkdir(exist_ok=True)
import json


def require(condition, message):
    if not checker.check(message, bool(condition)):
        raise AssertionError(message)


def val(n, p):
    require(n != 0, "finite valuation requires nonzero input")
    n, v = abs(n), 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def orbit_word(seed, count, a=3, eta=1):
    x, carry, odds = seed, 0, 0
    out = []
    for t in range(count):
        bit = x % 2
        carry = (a * carry + eta * 2**t) if bit else carry
        odds += bit
        x = (a * x + eta) // 2 if bit else x // 2
        require(2**(t+1)*x == a**odds*seed + carry, "orbit identity")
        out.append((t+1, odds, carry, x, bit))
    return out


def poly_product(a, b):
    c = [0] * (len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def poly_value(p, x):
    v = 0
    for c in reversed(p):
        v = v*x+c
    return v


def backward_tests():
    rows = []
    for a, eta, seed in ((3,1,1),(3,1,7),(3,1,27),(3,-1,5),(5,1,1)):
        for t,s,c,x,bit in orbit_word(seed,20,a,eta):
            require(c % 2 != 0, "odd first letter preserves odd carry")
            require(gcd(2**t,c)==1, "backward affine is primitive")
            for d in (1,2,4,5,8):
                poly = [comb(d,j)*2**(t*j)*(-c)**(d-j) for j in range(d+1)]
                require(gcd(*poly)==1, "power is primitive")
                value = poly_value(poly,x)
                require(value == a**(s*d)*seed**d, "power valuation identity")
                require(val(value,a)==d*(s+val(seed,a)), "valuation scales with degree")
                # Q((a^s X+c)/2^t)^d = a^(sd) X^d, exactly.
                original = [0]*d+[a**(s*d)]
                content = gcd(*original)
                require(content==a**(s*d), "complete original content")
                primitive = [z//content for z in original]
                require(primitive == [0]*d+[1], "primitive pullback is X^d")
                require(a**val(value,a) <= abs(value), "integer ceiling")
                if t==1 and d==5:
                    rows.append(dict(a=a,eta=eta,seed=seed,t=t,s=s,c=c,x=x,
                                     degree=d,value=value,valuation=val(value,a),
                                     original_content=content,primitive=primitive))
    # An actual joint-congruence affine lattice, at x=2, modulus=6.
    # P=2Y+2 has norm sqrt(8)<6/2, but P(2)=6 is nonzero.
    require(6>2**2 and 2**2+2**2 < (6//2)**2, "Euclidean cutoff witness")
    require(2*2+2 == 6, "CRT witness evaluation")
    return dict(power_checks=5*20*5, witnesses=rows,
                crt_euclidean_counterexample=dict(x=2,modulus=6,slope=2,constant=2))


def word_residue(word,a=3,eta=1):
    carry, odds = 0,0
    for t,bit in enumerate(word):
        if bit:
            carry=a*carry+eta*2**t
            odds+=1
    modulus=2**len(word)
    residue=(-carry*pow(a**odds,-1,modulus))%modulus
    seed=residue or modulus
    x=seed
    for bit in word:
        require(x%2==bit,"positive finite realizer follows every letter")
        x=(a*x+eta)//2 if bit else x//2
    return seed


def finite_realizers():
    schedules={}
    d=4
    tm=[]
    for i in range(16):
        tm.extend([1]*d+[0])
        d+=1+i.bit_count()%2
        if i in (3,7,15):
            schedules[f"bounded_increment_{i+1}"]=tm[:]
    ramp=[]
    for i in range(1,13):
        ramp.extend([1]*(2*i)+[0]*i)
        if i in (4,8,12):
            schedules[f"two_thirds_{i}"]=ramp[:]
    rows=[]
    for name,word in schedules.items():
        seed=word_residue(word)
        rows.append(dict(name=name,length=len(word),seed=str(seed),seed_bits=seed.bit_length()))
    return rows


def integer_valued_repair():
    rows=[]
    for d in (2,3,4,8,16,32):
        poly=[1]
        for j in range(1,d+1):
            poly=poly_product(poly,[j,1])
        require(gcd(*poly)==1,"rising factorial is coefficient primitive")
        fd=prod(range(1,d+1))
        for m in range(1,60):
            value=poly_value(poly,m)
            require(value%fd==0,"nontrivial fixed value divisor")
            require(value==fd*comb(m+d,d),"integer-valued normalization")
        # Its gain against exact evaluation is nonpositive for every m;
        # its coefficient norm is (d+1)!, its universal two/three divisor d!.
        require(sum(poly)==fd*(d+1),"positive coefficient norm")
        smooth=2**val(fd,2)*3**val(fd,3)
        require(smooth<sum(poly),"fixed two-place divisor cannot pay norm")
        rows.append(dict(degree=d,coefficient_gcd=1,fixed_divisor=str(fd),
                         v2=val(fd,2),v3=val(fd,3),norm=str(sum(poly))))
    # Sharp finite-difference bound: d(P) | d! * content(P).
    # Forward/backward depth binomials get one deep factor only.
    for p in (2,3,5):
        for depth in (3,4,5):
            z=p**depth
            for d in range(1,min(z,50)):
                require(val(comb(z,d),p)==depth-val(d,p),"one deep factor valuation")
    return rows


def fixed_divisor_checks():
    # For a primitive degree-d polynomial, the fixed divisor at prime p
    # is at most v_p(d!). A parity cylinder has unit step at every odd p.
    checks=0
    for d in range(1,13):
        families=[]
        falling=[1]
        for j in range(d):
            falling=poly_product(falling,[-j,1])
        families.append(falling)
        families.append([(-1)**j*(j*j+2*j+3) for j in range(d)]+[1])
        for poly in families:
            require(gcd(*poly)==1,"primitive polynomial")
            for t in (1,4,9):
                for residue in (1,7,2**t-1):
                    fixed=gcd(*(poly_value(poly,residue+2**t*k) for k in range(d+1)))
                    require(fixed != 0,"nonzero polynomial has a nonzero sampled value")
                    for p in (3,5):
                        require(val(fixed,p)<=val(prod(range(1,d+1)),p),"fixed divisor factorial ceiling")
                    checks+=1
    return checks


def mahler_first_test():
    # The two branch power curves Z=Q^c induce c'=(1+2c)/4,
    # respectively c'=(3+2c)/4. Their fixed slopes disagree.
    require(Q(1,2)!=(Q(3,2)),"no common invariant power curve")
    shifts={0}
    counts=[]
    for k in range(1,8):
        shifts={2*s+b*4**(k-1) for s in shifts for b in (1,3)}
        require(len(shifts)==2**k,"all branches have distinct shifts")
        require(min(shifts)==2**(k-1)*(2**k-1),"exact composed nome shift")
        counts.append(dict(level=k,branches=len(shifts),first=min(shifts),last=max(shifts)))
    # Actual Q=q^4 and a0=(2/3) q z0^2, a1=(2/3) q z1^2.
    points=[((40,-32),(87,-63)),((40,-32),(97,-69))]
    dets=[a*d-b*c for ((a,b),(c,d)) in points]
    require(dets==[264,344],"actual-nome independence in powers of two and three")
    return dict(power_curve_fixed_slopes=["1/2","3/2"],branch_counts=counts,
                exponent_determinants=dets)


def reverse_residue_checks():
    # The reverse-modulus lift digits are exactly the original source bits.
    # This identifies the information the suggested reverse-dynamics repair
    # would need to improve; it is not an independent arithmetic oracle.
    words=[]
    for a,eta,seed in ((3,1,7),(3,1,27),(3,-1,5),(5,1,1)):
        word=[r[-1] for r in orbit_word(seed,100,a,eta)]
        words.append((a,eta,seed,word))
    word=[1,1,1,0]
    for i in range(6):
        word += [1]*(7+5*i+i.bit_count()%2)+[0]+[1,1,0,1,0]*(5+i)
    words.append((3,1,None,word))
    rows=[]
    for a,eta,seed,word in words:
        D,r,carry,residue=1,0,0,0
        lifts=[]
        for t,bit in enumerate(word):
            Dnext=D*a**bit
            base=a**bit*r+eta*bit
            delta=base%2
            rnext=(base+delta*Dnext)//2
            carry=a**bit*carry+eta*bit*2**t
            residue+=delta*2**t
            require(0<=rnext<Dnext,"canonical backward residue")
            require(2**(t+1)*rnext-carry==Dnext*residue,"original lift integer")
            modulus=2**(t+1)
            require(residue==(-carry*pow(Dnext,-1,modulus))%modulus,"lift digits equal source bits")
            if seed is not None:
                require(delta==((seed>>t)&1),"actual integer has finitely many lift digits")
            lifts.append(delta)
            D,r=Dnext,rnext
        rows.append(dict(a=a,eta=eta,seed=seed,length=len(word),
                         one_lift_positions=[i for i,x in enumerate(lifts) if x],
                         source_residue=str(residue)))
    return rows


def main():
    out=dict(backward=backward_tests(),finite_realizers=finite_realizers(),
             integer_valued_repair=integer_valued_repair(),
             fixed_divisor_checks=fixed_divisor_checks(),mahler=mahler_first_test(),
             reverse_residues=reverse_residue_checks())
    target=OUTPUT / (Path(__file__).stem+'.json')
    target.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:(len(v) if isinstance(v,list) else v) for k,v in out.items()},indent=2))


if __name__=='__main__':
    main()
