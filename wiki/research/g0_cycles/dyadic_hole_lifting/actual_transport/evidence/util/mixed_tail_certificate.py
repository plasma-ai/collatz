"""Proof-bearing rational separation and finite oracle-free decoder checks."""
from fractions import Fraction as F
from itertools import product
import json
from arithmetic import word, states, require

def alpha_bounds():
    lo, hi = F(158496, 100000), F(158497, 100000)
    require(2**158496 < 3**100000 < 2**158497, 'certified logarithm bracket')
    min_delta = F(100)
    for r in range(1, 36):
        for ff in range(r, r + 2*((r+6)//4) + 1, 2):
            aa, bb = r*lo-ff, r*hi-ff
            require(not aa <= 0 <= bb, 'small denominator separation')
            dd = min(abs(aa), abs(bb))
            min_delta = min(dd, min_delta)
            require(dd > F(1, 26), 'delta > 1/26 for r <= 35')
    require(36*(lo-F(3,2))-3 > F(1,26), 'large r separation')
    require(9*F(1023,1024)*128 > 640, 'mixed norm bands separated')
    return dict(alpha_interval=[str(lo),str(hi)], small_delta_lower=str(min_delta),
                H_norm_upper=640, L_norm_lower='9207/8')


def residue(x, p, r):
    mod = p**r
    return x.numerator * pow(x.denominator, -1, mod) % mod


def decode3(z, r, K, a, k):
    """The oracle is only (K,a,k). No exponent word is supplied to this function."""
    dec = []
    for j in range(1, r):
        i = (a-j) % K
        m = r-j+1
        previous_parity = k % 2 if i == 0 else 1
        predecessor_mod3 = pow(2, -previous_parity, 3)
        target = (3*predecessor_mod3+1) % 9
        allowed = [k] if i == K-1 else [1,3]
        choices = [e for e in allowed if pow(2,e,9)*z % 9 == target]
        require(len(choices) == 1, 'unique ternary digit')
        e = choices[0]
        num = (pow(2,e,3**m)*z-1) % (3**m)
        require(num % 3 == 0, 'integral ternary update')
        z = (num//3) % (3**(m-1))
        dec.append(e)
    return dec


def decode2(z, r):
    ss = 0
    dec = []
    while ss < r-3:
        yy = 3*z+1
        require(yy != 0, 'nonzero binary next numerator')
        e = (yy & -yy).bit_length()-1
        require(e in (1,3), 'forced BOD exponent')
        z = yy // (2**e)
        ss += e
        dec.append(e)
    return dec


def tails():
    checks3 = checks2 = 0
    # Exhaustive local decoder test, not the asymptotic probability domain.
    # E=27, K=17 is an upper convergent; all 625 BOD words are reconstructed.
    for choices in product(range(5), repeat=4):
        ty = [int(c == 4) for c in choices]
        pe = [c % 4 for c in choices]
        w = word(ty, pe, 1, 3+2*sum(ty))
        xs, K, E, D = states(w)
        for a in [0,1,4,8,16]:
            for r in [2,3,8,15]:
                dd = decode3(residue(xs[a],3,r),r,K,a,w[-1])
                require(dd == [w[(a-j)%K] for j in range(1,r)], 'decoded backward word')
                checks3 += 1
        for a in range(8):
            for r in [4,6,9]:
                dd = decode2(residue(xs[a],2,r),r)
                require(dd == w[a:a+len(dd)], 'decoded forward word')
                checks2 += 1
    # Exact combinatorial exponent checks for the binary constant.
    for r in range(1,10001):
        n = max(0,(r-1)//3)
        blocks = max(0,(n-6)//4)
        require(F(r,12)-blocks <= F(5,2), 'binary probability prefactor')
    # For sufficiently large M, k0 < .36 M, and #revealed blocks <= M/10.
    for M in [1000,2000,10000]:
        for ell in range(1,5):
            K = 4*M+ell
            k0_bound = F(158497,100000)*K + 1 - 6*M - (ell-1)
            require(k0_bound < F(9,25)*M, 'k0 < .36 M')
            require(k0_bound/4+2 < F(M,10), 'conditional block count')
    return dict(exhaustive_sources=625, ternary_decodings=checks3, binary_decodings=checks2,
                oracle='K,a,k only; all preceding nonclosing exponents have odd parity')


def controls():
    result = []
    for q,c,start in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17)]:
        x = start
        xs, es = [], []
        while x not in xs:
            xs.append(x)
            z = q*x+c
            e = (z & -z).bit_length()-1
            es.append(e)
            x = z // 2**e
        require(x == start, 'native control cycle closes')
        shift = F(c,q-2)
        for a,b,e in zip(xs,xs[1:]+xs[:1],es):
            require(2**e*(b+shift) == q*(a+shift)+(2**e-2)*shift,
                    'shifted affine comparison keeps constant')
        result.append(dict(q=q,c=c,cycle=xs,exponents=es,shift=str(shift)))
    return result


if __name__ == '__main__':
    print(json.dumps(dict(mixed=alpha_bounds(), tails=tails(), controls=controls())))
