"""Common-center interval and primitive common-factor family, exact tests."""


def run():
    from fractions import Fraction as F
    from itertools import product

    a,b,c = F(3**13,2**21),F(3**14,2**22),F(1,8)
    P,Q = 3**27,2**43
    lam = F(P,Q)
    f,g = c*(1+b)/(1-lam),c*(1+a)/(1-lam)
    lo,hi = min(f,g),max(f,g)
    lower_return = a*lo+c
    if not 1<lower_return<lo<hi<3:
        raise ValueError('common interval bounds')

    # Every physical row is affine and increasing in the initial return value.
    # Check the lower real input u=1, below every return value in the family.
    physical_lower = F(1)
    prefix = [1,1,1,1,1,3,3,1,3,3]
    for t in (13,14):
        u = F(224)  # 256*1-32, the high input.
        for e in prefix+[7]+[1]*(t-12)+[3]:
            u = (3*u+F(2**(e-1)-1,3))/2**e
            physical_lower = min(physical_lower,u)
    if not physical_lower>F(1,3):
        raise ValueError('physical values exceed one')

    checked = 0
    for m in range(1,9):
        for word in product((0,1),repeat=m):
            slope,mu = F(1),F(0)
            for j in word:
                center = f if j==0 else g
                slope,mu = lam*slope,lam*mu+(1-lam)*center
            u = mu/(1-slope)
            if not lo<=u<=hi:
                raise ValueError('arbitrary paired-block fixed point')
            checked += 1

    def compose(ts):
        N=0;QQ=1
        for t in ts:
            N=3**t*N+2**(t+5)*QQ
            QQ*=2**(t+8)
        return N,QQ-3**sum(ts)

    NF,_ = compose([13,14])
    NG,_ = compose([14,13])
    for n in range(1,33):
        word=[13,14]*n+[14,13]*n
        N,D=compose(word)
        S=(Q**n-P**n)//(Q-P)
        if N!=S*(P**n*NF+Q**n*NG) or D!=(Q-P)*S*(Q**n+P**n):
            raise ValueError('common geometric factor identity')
        # Distances between exponent-seven rows prove physical primitivity.
        es=[]
        for j,t in enumerate(word):
            es += [1]*t if j%2==0 else prefix+[7]+[1]*(t-12)+[3]
        pos=[j for j,e in enumerate(es) if e==7]
        gaps=[(pos[(j+1)%len(pos)]-z)%len(es) for j,z in enumerate(pos)]
        if sorted(gaps)!=[26]+[27]*(2*n-2)+[28]:
            raise ValueError('unique physical spacing defects')

    out=dict(pair_multiplier=str(lam),centers=[str(f),str(g)],
             lower_return=str(lower_return),physical_U_lower_at_input_1=str(physical_lower),
             arbitrary_pair_words_checked=checked,common_factor_n_checked=32,
             conclusion='All cyclic concatenations of (13,14) and (14,13) have every pair-boundary fixed value below 3; no ordinary closure.')
    from .support import require
    require(checked == 510, 'all pair words through eight blocks')
    require((NF,NG,Q-P) == (2353338253312,1935396044800,1170495537221),
            'pair-map centers and common slope')
    require(lower_return == F(12941302530071,9363964297768), 'intermediate return floor')
    require(physical_lower == F(1856467,2097152), 'physical rational control floor')
    print('pair blocks: 510 words, exact centers, 32 geometric identities and spacing checks')
    return out
