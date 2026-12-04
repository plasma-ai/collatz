"""Exact first test of the squared-argument Hadamard repair.

Finite original sources are held fixed across every tested prefix.  The
forty-letter sources are explicit finite CRT controls, not infinite orbits.
No floating diagnostic is used by an assertion.
"""
from fractions import Fraction as F
from functools import reduce
from itertools import product
from math import gcd, log2
from .checks import need

P, Q, D = 243, 128, 115


def val2(n):
    return None if not n else (abs(n) & -abs(n)).bit_length() - 1


def evalpoly(coeffs, seed):
    return sum(c * seed**j for j, c in enumerate(coeffs))


def report(coeffs, seed, guaranteed=None):
    g = reduce(gcd, coeffs, 0)
    need(g > 0, 'zero coefficient vector')
    primitive = [c // g for c in coeffs]
    value = evalpoly(primitive, seed)
    height = max(map(abs, primitive))
    precision = val2(value)
    ceiling = sum(abs(seed)**j for j in range(len(coeffs)))
    if value:
        need(2**precision <= ceiling * height, 'integer consumer')
    if guaranteed is not None:
        guaranteed -= val2(g)
        need(value % 2**max(0, guaranteed) == 0, 'claimed precision')
    return {'coefficients': list(map(str, coeffs)), 'content': str(g),
            'primitive': list(map(str, primitive)), 'value': str(value),
            'nonzero': bool(value), 'actual_precision': precision,
            'guaranteed_precision': guaranteed, 'height': str(height),
            'log_height_diagnostic': log2(height),
            'actual_deficit_diagnostic': None if not value else
                log2(ceiling) + log2(height) - precision,
            'certified_deficit_diagnostic': None if guaranteed is None else
                log2(ceiling) + log2(height) - guaranteed}


def numerator(word, p=P, q=Q):
    b = 0
    for i, s in enumerate(word):
        b = p * b + (p - q) * s * q**i
    return b


def lift(word):
    mod = Q**len(word)
    r = numerator(word) * pow(P**len(word), -1, mod) % mod
    y = r + mod * ((107-r) * pow(mod, -1, D) % D)
    z = (36*y-172)//115
    need(y >= 107 and y % 115 == 107 and 115*z+172 == 36*y,
         'original class')
    x = z-1
    yy = y
    for s in word:
        need(yy % Q == s, 'binary lift')
        yy = (P*yy-D*s)//Q
        for bit in ('1101110' if s == 0 else '1110110'):
            need(x % 2 == int(bit), 'literal original prefix')
            x = (3*x+1)//2 if x % 2 else x//2
    need(115*(x+1)+172 == 36*yy, 'literal original endpoint')
    return y, z


def original_test(word):
    y0, z0 = lift(word)
    ys, b, b2 = [y0], 0, 0
    rows = []
    first_run = None
    if 1 in word:
        j = word.index(1)
        end = j
        while end < len(word) and word[end] == 1:
            end += 1
        if end < len(word):
            first_run = (j, end-j, end)
    for m, s in enumerate(word, 1):
        i = m-1
        b = P*b+D*s*Q**i
        b2 = P*P*b2+(P*P-Q*Q)*s*Q**(2*i)
        ys.append((P*ys[-1]-D*s)//Q)
        need(Q**m*ys[-1] == P**m*y0-b, 'prefix')
        naive = [172**2*P**(2*m)-36**2*b2,
                 2*115*172*P**(2*m), 115**2*P**(2*m)]
        lin = [172*P**m-36*b, 115*P**m]
        sq = [lin[0]**2, 2*lin[0]*lin[1], lin[1]**2]
        # The fully priced cross term, lifted to the original source.
        cross = [0, 0, 0]
        bi = 0
        for i, ss in enumerate(word[:m]):
            wt = 72*P*D*ss*P**(2*(m-1-i))*Q**i
            cross[0] += wt*(172*P**i-36*bi-36*Q**i)
            cross[1] += wt*115*P**i
            bi = P*bi+D*ss*Q**i
        need([a-c for a,c in zip(naive,cross)] == sq,
             'cross-term completion is not the prefix square')
        g1 = gcd(*lin)
        need(reduce(gcd,sq,0) == g1*g1, 'square content')
        h1 = max(map(abs,lin))//g1
        h2 = max(map(abs,sq))//(g1*g1)
        need(h1*h1 <= h2 <= 2*h1*h1, 'square height')
        if first_run and m > first_run[2]:
            j, ell, _ = first_run
            need(val2(evalpoly(naive,z0)) == 14*j+7*ell+5,
                 'fixed diagonal valuation formula')
        if m >= 8:
            rows.append({'m':m, 'binary':True,
                         'naive_squared_argument':report(naive,z0),
                         'linear_prefix':report(lin,z0,7*m+2),
                         'cross_term_completed':report(sq,z0,14*m+4)})
    return {'word': ''.join(map(str,word)), 'y0':str(y0), 'z0':str(z0),
            'first_one_run':first_run, 'rows':rows}


def full_digit(seed, p, q):
    y, b, b2 = seed, 0, 0
    rows = []
    for m in range(1,41):
        s = y % q
        y = p*((y-s)//q)+s
        b = p*b+(p-q)*s*q**(m-1)
        b2 = p*p*b2+(p*p-q*q)*s*q**(2*(m-1))
        lin = [-b,p**m]
        sq = [b*b,-2*b*p**m,p**(2*m)]
        naive = [-b2,0,p**(2*m)]
        need(evalpoly(lin,seed) == q**m*y, 'full-digit prefix')
        if m >= 8:
            rows.append({'m':m,'digit':s,
                         'naive':report(naive,seed),
                         'completed':report(sq,seed,2*m*val2(q))})
    return {'p':p,'q':q,'seed':seed,'rows':rows}


def shortcut(seed,p,c):
    x, a, b = seed,1,0
    rows=[]
    for m in range(1,41):
        if x % 2:
            a,b = p*a,p*b+c*2**(m-1)
            x=(p*x+c)//2
        else:
            x//=2
        need(a*seed+b == 2**m*x, 'shortcut prefix')
        if m>=8:
            rows.append({'m':m,'state':str(x),
                         'linear':report([b,a],seed,m),
                         'square':report([b*b,2*a*b,a*a],seed,2*m)})
    return {'p':p,'c':c,'seed':seed,'rows':rows}


def ceiling_control(p):
    z,a,b=4,1,0
    rows=[]
    for m in range(1,41):
        deposit=(-p*z)%128
        z=(p*z+deposit)//128
        a,b=p*a,p*b+deposit*128**(m-1)
        need(a*4+b == 128**m*z, 'ceiling prefix')
        if m>=8:
            rows.append({'m':m,'state':str(z),
                         'linear':report([b,a],4,7*m),
                         'square':report([b*b,2*a*b,a*a],4,14*m)})
    return {'p':p,'q':128,'seed':4,'rows':rows}


def normalization_checks():
    # Exact mechanical formal tape, O(t)=floor(log_3(2**t)).
    # It is a recurrence countermodel, not an ordinary integer Collatz orbit.
    p,e,o,even_count=1,0,0,0
    rows=[]
    for t in range(300):
        bit=int(3**(o+1)<=2**(t+1))
        if bit:
            p,e,o=3*p,3*e,o+1
        else:
            e+=2**t
            even_count+=1
        lam=F(p,2**(t+1))
        cc=F(e,p)
        need(F(1,3)<lam<=1, 'mechanical multiplier range')
        need(even_count <= cc <=3*even_count, 'unbounded deposits')
        if t+1 in (10,100,300):
            rows.append({'t':t+1,'odd_count':o,'even_count':even_count,
                         'lambda':str(lam),'c':str(cc),
                         'w':str(F(p+e,2**(t+1)))})
    # The first even step already distinguishes the two proposed tail laws.
    need(F(3)+1 == F(4) and F(3)+0 != F(4), 'tail-sign test')
    return {'mechanical_formal_tape':rows,
            'wrong_odd_tail_at_even_prefix':{'z0':3,'c1':1,'Xi1':4,
                                           'correct_even_tail':1,'odd_tail':0},
            'scope':'Formal recurrence only; no integer H2 counterexample.'}


def three_direction_test():
    # Every affine exceptional-line arrangement on the nine preimages.
    maxima=[]
    for size in (1,2,3):
        best=0
        for shifts in product(range(3),repeat=size):
            counts=[0,0]
            for a,b in product(range(3),repeat=2):
                bit=sum((a+j*b+shifts[j])%3 == 1
                        for j in range(size))%2
                counts[bit]+=1
            best=max(best,*counts)
        need(best == {1:6,2:5,3:7}[size], 'three-direction maximum')
        maxima.append(best)
    six=[sum((a+j*b)%3 == 1 for j in range(6))%2
         for a,b in product(range(3),repeat=2)]
    need(six == [0]*9, 'six-direction obstruction')
    beta=F(7,9)**6+F(1,20)+F(45,1000)
    need(beta < F(1,3), 'paid three-cluster bound')
    return {'one_layer_maxima_out_of_nine':maxima,
            'six_direction_bits':six,'paid_beta':str(beta)}


def quinary_plateau_test():
    rows=[]
    for i in range(4):
        u=F(2*i+1,8)
        counts=[0,0]
        for a in range(5):
            bit=sum(int(m*(a+u))%5%2 for m in (1,2,4))%2
            counts[bit]+=1
        rows.append({'future':str(u),'counts':counts})
    need([r['counts'] for r in rows] == [[3,2],[1,4],[1,4],[3,2]],
         'changed quinary plateau law')
    return rows


def run():
    patterns=['0'*20,'1'*20,'1'+'0'*19,'0'+'1'*19,'01'*10,
              '01101001100101101001','00110100011101110010']
    result={'retained_original_lifts':[original_test(tuple(map(int,w)))
                                      for w in patterns],
            'forty_letter_fixed_sources':[original_test(tuple(map(int,w*2)))
                                         for w in patterns],
            'full_digit_controls':[full_digit(4,243,128),
                                   full_digit(27,3,2),
                                   full_digit(4,3125,128),
                                   full_digit(1000,3125,128)],
            'shortcut_controls':[shortcut(4,3,1),shortcut(5,3,-1),
                                 shortcut(17,3,-1),shortcut(27,5,1)],
            'full_digit_seed_four_zero_line':[ceiling_control(243),
                                              ceiling_control(3125)],
            'normalization':normalization_checks(),
            'quinary_plateau':quinary_plateau_test(),
            'three_direction':three_direction_test()}
    return result
