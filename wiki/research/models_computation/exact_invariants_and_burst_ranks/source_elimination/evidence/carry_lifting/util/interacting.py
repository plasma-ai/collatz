"""Exact first tests of interacting edits and the two-E-block lift.

The bounded two-block test excludes only its stated class.  It does not
decide the supplier, all cuts, all inverse words, or arbitrary odd excess.
"""
from pathlib import Path
from itertools import combinations
import json

ROOT = Path(__file__).resolve().parents[2]
f = json.loads((ROOT / 'late_boundary/assets/fixed_source.json').read_text())
N = f['N0'] + f['P'] * f['j']
D, C0 = f['D'], f['C0']


def need(ok, label):
    if not ok:
        raise ValueError(label)


def v3(x):
    if not x:
        return None
    s = 0
    while x % 3 == 0:
        x //= 3
        s += 1
    return s


def affine(w):
    c = b = 0
    for j, letter in enumerate(w):
        if letter == 'O':
            c = 3*c + 2**j
            b += 1
    return len(w), b, c


def path(x, word):
    for z in word:
        need((x % 2 == 1) == (z == 'O'), 'native parity')
        x = (3*x+1)//2 if z == 'O' else x//2
    return x


def orbit(n, cap=1000):
    out = []
    while n not in out and len(out) < cap:
        out.append(n)
        n = (3*n+1)//2 if n % 2 else n//2
    return out, n


def exchange_checks():
    checks = 0
    for L in range(2, 11):
        for mask in range(2**L):
            w = ''.join('O' if mask >> j & 1 else 'E' for j in range(L))
            # Take disjoint pairs (0,1), (2,3), ... .  Every selected
            # change has a distinct number of later odd letters.
            slots = [j for j in range(0, L-1, 2) if w[j] != w[j+1]]
            for sel in range(1, 2**len(slots)):
                z = list(w)
                rs = []
                expected = 0
                for k, j in enumerate(slots):
                    if sel >> k & 1:
                        r = w[j+2:].count('O')
                        rs.append(r)
                        expected += (1 if w[j] == 'O' else -1)*2**j*3**r
                        z[j], z[j+1] = z[j+1], z[j]
                delta = affine(''.join(z))[2] - affine(w)[2]
                need(delta == expected, 'disjoint additivity')
                need(len(set(rs)) == len(rs), 'distinct odd positions')
                need(v3(delta) == min(rs), 'valuation obstruction')
                checks += 1
    # Overlap really escapes the preceding valuation obstruction.
    need(affine('EEO')[2]-affine('OEE')[2] == 3, 'one overlap')
    need(affine('EOOEE')[2]-affine('OEEEO')[2] == -9, 'two odd carry')
    for k in range(1, 100):
        need(v3(4**k-1) == 1+v3(k), 'elementary lift identity')
    # Its initial ordinary guard is inhabited; no 2-adic-only witness.
    pairs=[]
    for t in range(6):
        n = 32*t+5
        need(path(n, 'OEEEO') == path(n+1, 'EOOEE'), 'whole overlap merger')
        pairs.append({'n': n, 'donor_physical': n+1, 'meeting': path(n, 'OEEEO')})
    return {'exact_disjoint_tests': checks, 'overlap_positive_examples': pairs}


def grouped_critical():
    # A first test of moving whole groups, keeping both clock and count.
    # L11642 already supplies the general local no-payment statement;
    # this small test only diagnoses the proposed edit construction.
    rows=[]
    for k in range(1, 7):
        L, b = 3*k, 2*k
        w = 'OOE'*k
        c0 = affine(w)[2]
        congruent=[]
        for pos in combinations(range(L), b):
            c = sum(3**(b-1-i)*2**j for i, j in enumerate(pos))
            if (c-c0) % 3**b == 0:
                congruent.append({'positions': list(pos), 'delta_over_divisor': (c-c0)//3**b})
        rows.append({'k': k, 'length': L, 'odds': b, 'congruent_words': congruent})
    return rows


def two_blocks(j, pmax):
    """Complete O^q E^b O^r E^c O^s test up to pmax O letters.

    q>=0, b,c,r,s>=1. All first/intermediate partial O runs remain.
    The all-word price bound of L11642 gives E<=floor(3*pmax/5),
    so this rectangular b,c cap contains every paying word in this class.
    Final O run must be complete for a canonical endpoint.  The modular
    precision is pmax+1 trits; an exhausted precision is never a hit.
    """
    n_exp = f['N0'] + f['P']*j
    qmax = 1+v3(n_exp)  # LTE for H0=4*(2^N-1), N even.
    emax = 3*pmax//5
    # Full affine numerator Hout=(u*H0-bias)/den, H0=4*2^N-4.
    # A uniform bound proves that the leading-coefficient comparison is
    # exact for every tested word, including the equality case.
    size = pmax+emax
    constant_bound = 3**pmax*abs(D-C0)+D*2**size*(4+3**pmax)
    need(n_exp > constant_bound.bit_length()+1, 'uniform exact price dominance')
    need(n_exp > size+2*pmax+20, 'positive actual ranks')
    mod0 = 3**(pmax+1)
    h0 = (4*(pow(2,n_exp,mod0)-1)) % mod0
    need(v3(h0) == qmax, 'initial whole divisor')
    hits=[]; tested=0; max_native_odds=0; max_ratio=None; best=None
    for q in range(min(qmax,pmax-2)+1):
        mod1=3**(pmax+1-q)
        h1=(2**q*h0//3**q) % mod1
        for b in range(1,emax):
            h2=(2**b*(h1-1)+1) % mod1
            vr=v3(h2)
            maxr=min(pmax-q-1, vr if vr is not None else pmax-q)
            for r in range(1,maxr+1):
                mod3=3**(pmax+1-q-r)
                h3=(2**r*h2//3**r) % mod3
                for c in range(1,emax-b+1):
                    h4=(2**c*(h3-1)+1) % mod3
                    s=v3(h4)
                    if not s or q+r+s>pmax:
                        continue
                    # s is the exact final valuation at this precision.
                    p=q+r+s; ell=p+b+c
                    u=2**ell; den=3**p
                    bias=2**(r+c+s)*(2**b-1)*3**q + 2**s*(2**c-1)*3**(q+r)
                    L=den*2**36-4*D*u
                    K=den*(D-C0)+D*(4*u+bias)
                    need(abs(K)<=constant_bound, 'full price constant bound')
                    tested+=1; max_native_odds=max(max_native_odds,p)
                    if max_ratio is None or den*max_ratio[1]>max_ratio[0]*u:
                        max_ratio=(den,u)
                        best={'q':q,'b':b,'r':r,'c':c,'s':s,'O':p,'E':b+c,'L':L,'K':K}
                    if L>0 or (L==0 and K>0):
                        hits.append({'q':q,'b':b,'r':r,'c':c,'s':s,'O':p,'E':b+c,'L':L,'K':K})
    return {'j':str(j),'odd_cap':pmax,'even_cap':emax,'initial_v3':qmax,
            'native_canonical_endpoints':tested,'max_observed_odds':max_native_odds,
            'best_leading_ratio':best,'hits':hits,
            'scope':'two E-blocks only, fixed boundary, total O<=odd_cap; no all-word or all-excess inference'}


def regressions():
    a,_=orbit(31); b,_=orbit(27)
    need(a[23]==b[26]==167, 'partial normalization merger')
    need(path(167,'O')==251 and path(251,'O')==377, 'source replay')
    # This is inverse odd normalization of H=168, not forward O steps.
    need((2*168)//3 == 112, 'max inverse odd normalization')
    donors=[]
    for Q in range(2,32,2):
        if Q%3:
            values,end=orbit(Q-1)
            need(end in values,'complete smaller-donor orbit')
            need(111 not in values,'full ordinary donor cycles avoid head111')
            donors.append(Q)
    values,end=orbit(1)
    need(end in values,'complete Q2 orbit')
    need(5 not in values,'R4 early cut impossible for Q2 at every clock')
    need(path(3,'OOEE')==2,'R4 later actual cut works')
    return {'original_rank':32,'donor_rank':28,'meeting':167,'clocks':[23,26],
            'inverse_odd_normalized_rank':112,'all_smaller_canonical_ranks_checked':donors,
            'R4_cut1':5,'R4_cut4':2}


def retained_payer():
    j=f['calibration_j'];w=f['calibration_word']
    n_exp=f['N0']+f['P']*j
    p=w.count('O');mod=3**(p+1)
    h=(4*(pow(2,n_exp,mod)-1))%mod
    u,bias,den=1,0,1;partial=False
    for z in w:
        if z=='O':
            need(h%3==0,'calibration whole O divisor')
            h=2*h//3;mod//=3;h%=mod
            u*=2;bias*=2;den*=3
        else:
            partial |= h%3==0
            h=(2*h-1)%mod
            u*=2;bias=2*bias+den
    need(w[-1]=='O' and h%3!=0,'canonical payer')
    L=den*2**36-4*D*u
    K=den*(D-C0)+D*(4*u+bias)
    need(n_exp>abs(K).bit_length()+1,'calibration original-price dominance')
    need(L>0 or (L==0 and K>0),'calibration strict original price')
    need(partial,'retain partial O runs')
    return {'j':j,'word':w,'O':p,'E':len(w)-p,
            'E_blocks':sum(z=='E' and (i==0 or w[i-1]!='E') for i,z in enumerate(w)),
            'partial_O':partial,'L':L,'K':K,
            'source_clock_offset':36,'donor_clock_offset':2+len(w)}


def early_guard():
    source='OOEO';donor='OEOOOEE'
    need(affine(source)==(4,3,23),'early source affine word')
    need(affine(donor)==(7,4,103),'early donor affine word')
    power_mod=pow(2,f['P'],3**27)
    need((power_mod-1)%3**24==0,'period lift begins at trit24')
    lift_unit=((power_mod-1)//3**24)%27
    coefficient=(8*pow(2,f['N0']+36,27)*lift_unit)%27
    need(coefficient==20,'all-j linear lift coefficient')
    for a in range(40):
        n=27+48*a;m=8*n//3+1
        need(path(n,source)==path(m,donor),'literal early merger')
        r=v3(m+1)
        Q=(m+1)*2**r//3**r
        need((Q<n+1)==(r>=3),'early original-price iff')
    residues=[]
    for j in list(range(27))+[f['j']]:
        e=f['N0']+f['P']*j
        modulus=1296*D
        numerator=(pow(2,e+36,modulus)-C0)%modulus
        need(numerator%D==0,'original integrality at guard modulus')
        nmod=numerator//D
        need(nmod%48==27,'original native early words')
        mmod=(8*nmod//3+2)%27
        need(mmod==(13+20*j)%27,'source-conditioned j guard')
        need((nmod%1296==1275)==(j%27==25),'complete guard class')
        residues.append({'j':str(j),'n_mod1296':nmod,'m_plus1_mod27':mmod,'pays_guard':j%27==25})
    return {'source_word':source,'donor_word':donor,'guard_n':[1275,1296],
            'guard_j':[25,27],'fixed_source':residues[-1],'all_27_j_cells_checked':True,
            'binomial_lift_unit_mod27':lift_unit,'all_j_linear_coefficient_mod27':coefficient}


def run_checks():
    return {'disjoint_and_overlap': exchange_checks(),
            'grouped_critical': grouped_critical(),
            'two_blocks_fixed': two_blocks(f['j'], 128),
            'two_blocks_calibration': two_blocks(25, 64),
            'regressions': regressions(), 'retained_payer': retained_payer(),
            'early_guard': early_guard()}
