"""Exact sparse, positive-gap and Green-filter evidence.

Uses only complete retained words, integer vectors and rational arithmetic.
No discovery solver or temporary-file import is needed. Called by main.py.
"""
from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction as F
from pathlib import Path

from util.core import compression, levels, numerators, projected, radix, require, shift_poly

ASSETS = Path(__file__).resolve().parents[1] / 'assets'

def band_word(r, A, J):
    b = [(j+1)*A//r-j*A//r for j in range(r)]
    k = [int(j*A % r in J) for j in range(r)]
    return [b[j]+k[j]-k[(j+1) % r] for j in range(r)]

def conv(poly, weights):
    r = len(poly)
    return [sum(v*poly[(q-j) % r]*(F(1, 2) if q < j else 1)
                for j,v in enumerate(weights) if v) for q in range(r)]

def two_runs():
    require(3**4020>5230**50*402**665,'exact two-run tail base')
    require(403**665<3**10*402**665,'exact tail monotonicity')
    out=[]; bypass=checked=0;maxg=0
    for r in range(2,402):
        for A in range(r+1,2*r):
            D=2**A-3**r
            if D<=0 or math.gcd(r,A)!=1 or A-r<4:continue
            span_bound=r-(r+4)//5
            if 10*3**span_bound*2**A<=D*3**r:
                bypass+=1;continue
            count=0;cellmax=0
            for l,d,e,f in itertools.combinations(range(1,A-r+1),4):
                J=set(range(l,d))|set(range(e,f))
                w=band_word(r,A,J)
                D,C=numerators(w)
                coeff=[0]*r
                for q,c in ((0,1),(l,-1),(d,1),(e,-1),(f,1)):coeff[q]=c
                N,s,span=compression(coeff,A)
                require(N.denominator==1 and N.numerator%3!=0,'unique last signed unit')
                require(span<=span_bound,'five-endpoint circular gap')
                require(abs(N)*3**r<10*3**span*2**A,'exact five-term bound')
                g=math.gcd(D,C[0])
                require(all(math.gcd(D,c)==g for c in C),'all phases same full conductor')
                require(math.gcd(D,N.numerator)==g and g<D,'exact finite exclusion')
                count+=1;checked+=1;cellmax=max(cellmax,g);maxg=max(maxg,g)
            out.append({'r':r,'A':A,'profiles':count,'max_gcd':cellmax})
    return {'bypass_cells':bypass,'checked_words':checked,'max_gcd':maxg,'cells':out}

def generic_compress(coeff,A,m):
    r=len(coeff);inv=pow(A,-1,r)
    times=sorted((q*inv%r,F(c)) for q,c in enumerate(coeff) if c)
    gaps=[((times[(j+1)%len(times)][0]-times[j][0])%r) or r for j in range(len(times))]
    i=gaps.index(max(gaps));s=times[(i+1)%len(times)][0];L=r-max(gaps)
    N=sum(c*m**(L-((j-s)%r))*F(2)**((s+(j-s)%r)*A//r-s*A//r) for j,c in times)
    return N,s,L

def periodic():
    # A/r < log_2(10/3) < 7/4 for an ordinary source with h>=3.
    require(10**4 < 2**7*3**4, 'strict ordinary slope ceiling')
    require(3**4020>5230**50*402**665,'five-term tail base')
    require(403**665<3**10*402**665,'five-term tail monotonicity')
    out=[];bypass=checked=0;maxg=0
    for r in range(2,402):
        for A in range(r+1,2*r):
            D=2**A-3**r
            if D<=0 or math.gcd(r,A)!=1 or 4*A>=7*r:continue
            t=A-r
            if r>=8 and 10*3**(r-(r+4)//5)*2**A<=D*3**r:
                bypass+=1;continue
            for pattern in ({0},{1}):
                J={q for q in range(1,t) if q%2 in pattern}
                w=band_word(r,A,J);D,C=numerators(w)
                P=[F(1,2) if q in J else F(1) for q in range(r)]
                shifted=shift_poly(P,2)
                H=[2*(a-b) for a,b in zip(P,shifted)]
                # The wrap-free long range has at most five signed unit terms.
                if r>=8:
                    require(t+2<=r,'no lifted support at the seam')
                    require(set(H)<={-1,0,1} and 0<sum(bool(v) for v in H)<=5,'five-term periodic boundary')
                N,s,span=compression(H,A)
                if r>=8:
                    require(N and N.numerator%3,'nonzero terminal signed unit')
                    require(span<=r-(r+4)//5,'five-endpoint temporal gap')
                g=math.gcd(D,C[0]);maxg=max(g,maxg)
                require(all(math.gcd(D,c)==g for c in C),'original full phase denominators')
                require(g<D,'finite periodic full-conductor exclusion')
                # 1-Y^2 need not be a conductor unit; only implication is used.
                require(math.gcd(D,N.numerator)%g==0,'divisibility preserved by nonunit filter')
                checked+=1
                out.append({'r':r,'A':A,'pattern':sorted(pattern),'J':sorted(J),
                            'gcd':g,'N':str(N),'span':span})
    return {'bypassed_cells':bypass,'checked_words':checked,'max_gcd':maxg,'finite_rows':out}

def green_numerator(r,A,m=3):
    require(math.gcd(r,A)==1,'one complete coprime coordinate')
    T=[0]*r
    for j in range(1,r+1):
        T[j*A%r]=m**(j-1)*2**(A-j*A//r)
    b,t=divmod(A,r)
    lhs=[2**b*a-m*c for a,c in zip(T,shift_poly(T,t))]
    rhs=[F(0)]*r
    rhs[t]=2**A-m**r
    require(lhs==rhs,'complete resolvent numerator identity')
    return T

def verify_green(word,Q,m=3,offset=1,require_order=True):
    D,C=numerators(word,m)
    r,A=len(word),sum(word)
    require(len(Q)==r and all(type(q) is int for q in Q), 'complete integer filter vector')
    k=levels(word)
    P=[F(1,2)**v for v in k]
    T=green_numerator(r,A,m)
    U=conv(T,P)
    require(all(U[j*A%r]==F(C[j])*P[j*A%r] for j in range(r)), 'all original cyclic numerators, exact phase normalization')
    Z=conv(T,Q)
    require(min(Z)>=0 and max(Z)>0,'one-sign Green numerator')
    V=conv(U,Q)
    require(V==conv(P,Z) and min(V)>0,'strict positive filtered numerator')
    H=conv(P,Q)
    if m==3:
        N,start,span=compression(H,A)
    else:
        N,start,span=generic_compress(H,A,m)
    require(N*m**(r-1-span)==V[start*A%r],'complete compression numerator identity')
    require(N>0,'nonvanishing with positive offset')
    require(N.denominator & (N.denominator-1)==0,'dyadic clearing only')
    g=math.gcd(abs(D),C[0])
    require(all(math.gcd(abs(D),c)==g for c in C),'same full conductor at every native cut')
    require(math.gcd(abs(D),N.numerator)%g==0,'full original conductor retained')
    red=radix(N.numerator,(2,m))[-1]
    require(g!=abs(D) or red>=abs(D),'every native ordinary control survives')
    actual_order=None
    actual_scales=None
    actual_ranks=None
    if m==3 and offset==1:
        lev,b,ranks=projected(word,C)
        actual_order=all(ranks[j]==j*A%r and lev[j]==k[j*A%r] for j in range(r))
        actual_scales=lev
        actual_ranks=[ranks[j] for j in range(r)]
        if require_order:require(actual_order,'actual ordered-phase source')
    S=sum(Q)
    R=[]
    z=S
    for q in Q:
        z+=q
        R.append(z)
    require([a-b for a,b in zip(R,shift_poly(R,1))]==Q,'exact cumulative transform')
    return {'r':r,'A':A,'D':str(D),'C':list(map(str,C)),'word':word,'Q':Q,
            'R':R,'R_min':min(R),'R_max':max(R),'Q_l1':sum(map(abs,Q)),
            'green_min':str(min(Z)),'green_max':str(max(Z)),
            'actual_fixed_order':actual_order,'N':str(offset*N),'N_base':str(N),
            'native_offset':offset,'native_phases':[str(offset*F(c,D)) for c in C],
            'start':start,'span':span,
            'actual_scales':actual_scales,'actual_ranks':actual_ranks,'arithmetic_scales':k,
            'ratio':float(F(red,abs(D))),'certificate':red<abs(D),'gcd':g}

def verify_positive_gap(w,R,m=3,offset=1):
    r,A=len(w),sum(w);D,C=numerators(w,m)
    require(len(R)==r and all(type(v) is int for v in R), 'complete retained integer antiderivative')
    lev=levels(w)
    require(C[0]==min(C) and min(lev)>=0,'actual minimum anchoring and nonnegative scales')
    p=[offset*F(1,2)**k for k in lev]
    U=[F(0)]*r
    for j in range(r):U[j*A%r]=offset*F(C[j],D)*F(1,2)**lev[j*A%r]
    b0,t=divmod(A,r)
    shiftedU=shift_poly(U,t);shiftedP=shift_poly(p,t)
    require(all(2**b0*u-m*v==z for u,v,z in zip(U,shiftedU,shiftedP)), 'complete convolution balance identity')
    gap=[u-v for u,v in zip(U,shift_poly(U,1))]
    if min(gap)<=0:
        return {'order_condition':False,'phases':list(map(str,[offset*F(c,D) for c in C]))}
    require(min(R)>=0 and any(R),'nonnegative nonzero multiplier')
    Q=[u-v for u,v in zip(R,shift_poly(R,1))]
    H=conv(p,Q);V=conv(gap,R)
    require(min(V)>0,'strictly positive convolved gaps')
    require(all(2**b0*u-m*v==z for u,v,z in zip(V,shift_poly(V,t),shift_poly(H,t))), 'filtered complete balance')
    if m==3:
        N,s,span=compression(H,A)
    else:
        N,s,span=generic_compress(H,A,m)
    require(N*m**(r-1-span)==D*V[s*A%r],'exact compression equals positive gap times full D')
    require(N*D>0,'nonzero and correct sign')
    require(N.denominator & (N.denominator-1)==0,'only a dyadic denominator')
    g=math.gcd(abs(D),C[0])
    require(all(math.gcd(abs(D),c)==g for c in C),'full conductor at every original phase')
    require(math.gcd(abs(D),N.numerator)%g==0,'full conductor divisibility implication')
    red=radix(N.numerator,(2,m))[-1]
    if g==abs(D):require(red>=abs(D),'native ordinary control survives')
    out={'order_condition':True,'r':r,'A':A,'D':str(D),'gcd':g,
         'R_l1':sum(R),'R_min':min(R),'R_max':max(R),
         'Q_l1':str(sum(abs(q) for q in Q)), 'N':str(N), 'span':span,
         'ratio':float(F(red,abs(D))),'certificate':red<abs(D)}
    return out

def green_replay():
    inputs=json.loads((ASSETS/'green_filters.json').read_text())
    expected={
        'eight_time_obstruction':(8,7,-1,2),
        'dense_band':(40,34,-2,2),
        'wide_word':(40,175959,-1595,27795),
        'prime_word':(40,14044,-878,682),
        'dense_band_64':(64,106,-4,7),
        'dense_band_90':(90,255,-8,8),
        'nonidentity_13':(9,2,0,1),
    }
    require(set(inputs['green'])==set(expected),'all seven specified Green inputs')
    output={'green':{}}
    for name,row in inputs['green'].items():
        if 'asset' in row:
            word=json.loads((ASSETS/f"{row['asset']}.json").read_text())['word']
            rotation=row['rotation']
            word=word[rotation:]+word[:rotation]
        else:
            word=row['word']
        result=verify_green(word,row['Q'],require_order=row['require_order'])
        require(result['certificate'],'strict full-conductor certificate')
        require((row['window'],result['Q_l1'],result['R_min'],result['R_max'])==expected[name],
                'quoted window, norm and cumulative range')
        if name.startswith('dense_band'):
            require(word==inputs['green']['dense_band']['word'],'one complete dense source')
        if name=='eight_time_obstruction':
            require(word==band_word(17,27,{2,4,7}) and F(result['N'])==10360,
                    'specified source and exact eight-time compression')
        if name in ('wide_word','prime_word'):
            require(result['gcd']==(1 if name=='wide_word' else 929) and
                    max(result['actual_scales'])==(22 if name=='wide_word' else 17),
                    'mandatory full gcd and actual height')
        r,A=len(word),sum(word)
        P=[F(1,2)**k for k in levels(word)]
        H=conv(P,row['Q'])
        W=[j*A%r for j in range(row['window'])]
        require(all(H[q]==0 for q in W),'all requested exact cancelled times')
        if name=='dense_band_90':
            require(row['window']==10*r.bit_length() and result['Q_l1']==255 and result['Q_l1']<=r,'first test of complete norm/window consumer')
            require((sum(row['Q']),min(row['Q']),max(row['Q']))==(1,-7,6),
                    'linear-norm witness is outside the restricted signed class')
        if name=='nonidentity_13':
            require(not result['actual_fixed_order'],'arithmetic coordinates are not asserted to be actual ranks')
            D,C=numerators(word)
            require(F(C[0],D)>2 and max(C)>8*min(C),'complete wider source with h>2')
            require(word==[1]*12+[9] and (D,C[0])==(502829,1586131) and
                    max(result['actual_scales'])==7 and radix(F(result['N']).numerator)[-1]==85,
                    'quoted complete wider source and certificate')
        result['window']=row['window']
        output['green'][name]=result
        print(name,{k:result[k] for k in ('Q_l1','R_min','R_max','span','ratio','certificate')},flush=True)
    dual=inputs['eight_time_dual']
    word=dual['word'];r,A=len(word),sum(word)
    require(word==band_word(17,27,{2,4,7}) and dual['L']==8 and len(dual['dual'])==8,
            'exact source and dimension of the eight-time dual')
    P=[F(1,2)**k for k in levels(word)]
    f=[a-b for a,b in zip(P,shift_poly(P,1))]
    K=[[4*f[(q-j)%r]*(F(1,2) if q<j else 1) for j in range(r)]
       for q in [i*A%r for i in range(dual['L'])]]
    require(all(v.denominator==1 for line in K for v in line),'dual matrix has exact integer entries')
    dots=[sum(row[j]*a for row,a in zip(K,dual['dual'])) for j in range(r)]
    require(dots==dual['dual_dots'] and min(dots)>0,'exact eight-time strict dual')
    seven=inputs['seven_time_positive']
    require(seven['word']==word,'same complete source for exact maximum')
    check=verify_positive_gap(word,seven['R'])
    H=conv(f,seven['R'])
    require(all(H[i*A%r]==0 for i in range(7)),'seven zero times')
    require(check['span']==r-8,'maximal seven-zero window')
    # Verify the positive twisted shift that transports this seven-window
    # witness to every position. This also checks the exact algebra used by
    # the general feasibility-invariance proof.
    for s in range(r):
        j=s*A%r
        Rs=shift_poly(list(map(F,seven['R'])),j)
        Hs=conv(f,Rs)
        require(min(Rs)>=0 and Hs==shift_poly(H,j),'positive commuting window translation')
        require(all(Hs[((s+i)*A)%r]==0 for i in range(7)),'same length at every time')
    output['maximum_positive_window']={'word':word,'L_max':7,'dual':dual['dual'],'dual_dots':dots}
    row=inputs['constant_correction']
    require(row['constant']==1 and min(row['R'])==0 and max(row['R'])==3,'bounded constant repair')
    require(sum(row['R'])==298 and row['window']==24 and
            row['word']==inputs['green']['dense_band']['word'],'constant repair on the same dense source')
    R=[row['constant']]*len(row['R'])
    require(len(row['columns'])==len(row['correction']) and
            len(set(row['columns']))==len(row['columns']) and
            all(0<=q<len(R) for q in row['columns']), 'complete distinct correction coordinates')
    for q,c in zip(row['columns'],row['correction']):R[q]+=c
    require(R==row['R'],'exact retained lattice correction')
    result=verify_positive_gap(row['word'],R)
    P=[F(1,2)**k for k in levels(row['word'])]
    f=[a-b for a,b in zip(P,shift_poly(P,1))]
    H=conv(f,R)
    require(all(H[j*sum(row['word'])%len(R)]==0 for j in range(24)),'constant repair window')
    require(result['certificate'],'strict constant repair certificate')
    output['constant_correction']=result
    row=inputs['mixed_green_positive_pulse']
    word,Q=row['word'],row['Q']
    r,A=len(word),sum(word)
    require(len(Q)==r and all(type(q) is int for q in Q), 'complete integer one-pulse filter')
    D,C=numerators(word)
    P=[F(1,2)**k for k in levels(word)]
    H=conv(P,Q)
    Z=conv(green_numerator(r,A),Q)
    require(H[0]>0 and not any(H[1:]),'positive one-pulse forcing')
    require(min(Z)<0<max(Z),'Green sign is sufficient, not necessary')
    N,s,span=compression(H,A)
    require(N>0 and span==0 and radix(N.numerator)[-1]<D,'exact one-pulse positive certificate')
    require(N==F(29965,4) and sum(map(abs,Q))==102717,'quoted one-pulse arithmetic')
    require(math.gcd(D,N.numerator)%math.gcd(D,C[0])==0,'one-pulse original conductor implication')
    output['mixed_green_positive_pulse']={'D':str(D),'C':list(map(str,C)),
        'N':str(N),'green_min':str(min(Z)),'green_max':str(max(Z))}
    controls=[]
    for word,m,c in (([2],3,1),([1,1,3],3,1),([1,2],3,-1),
                     ([1,1,1,2,1,1,4],3,-1),([1,1,5],5,1),([1,3,3],5,1)):
        result=verify_green(word,[1]+[0]*(len(word)-1),m,c,require_order=False)
        D,C=numerators(word,m)
        phases=[c*F(x,D) for x in C]
        require(all(2**a*phases[(j+1)%len(word)]==m*phases[j]+c for j,a in enumerate(word)), 'native complete original-unit control')
        if phases[0].denominator==1:
            require(all(x.denominator==1 and int(x)%2==1 and x>0 for x in phases), 'ordinary control spacing and positivity')
            require(not result['certificate'],'ordinary control preserved')
        result.update({'multiplier':m,'offset':c})
        controls.append(result)
    D,C=numerators([1,3])
    require((D,C)==(7,[5,11]),'noncoprime rational 5/7 retained separately')
    output['controls']=controls
    output['noncoprime_rational']={'word':[1,3],'D':D,'C':C,'one_root_applied':False}
    # The large-period norm consumer uses the already qualified Rhin input.
    # These comparisons check its elementary constants without floating logs.
    require(4184*256<2**21 and 3**10>2**15,'same exact size bound as L11001')
    require(7*37>210,'threshold n>=36 suffices for 21-0.7(n+1)<0')
    require(3**50>2**79 and 4184**2<2**25,'linear norm consumer at r>=2^25')
    print('all exact Green-filter witness checks passed',flush=True)

def sparse_replay():
    data = two_runs()
    expected = [(5, 9), (6, 11), (7, 12), (7, 13), (8, 13), (8, 15),
                (9, 16), (9, 17), (10, 17), (10, 19), (11, 18), (13, 21), (17, 27)]
    require([(row['r'], row['A']) for row in data['cells']] == expected,
            'complete two-run exception cells')
    require((data['bypass_cells'], data['checked_words'], data['max_gcd']) == (20355, 647, 71),
            'complete two-run counts')
    data = periodic()
    cells = sorted({(row['r'], row['A']) for row in data['finite_rows']})
    require(cells == [(3, 5), (5, 8), (7, 12), (8, 13), (10, 17), (11, 18), (13, 21), (17, 27)],
            'complete periodic exception cells')
    require((data['bypassed_cells'], data['checked_words'], data['max_gcd']) == (8095, 16, 1),
            'complete periodic counts')
    print('  two-run closure: 647 words; period-two closure: 16 words', flush=True)


def positive_replay():
    inputs = json.loads((ASSETS/'positive_filters.json').read_text())
    require(len(inputs['candidates']) == 39, 'complete retained positive candidate set')
    require(set(inputs['mandatory']) == {'wide_word', 'prime_word'}, 'both mandatory positive filters')
    for name, row in inputs['candidates'].items():
        result = verify_positive_gap(row['word'], row['R'])
        require(result['order_condition'] and result['certificate'] == row['certificate'],
                'exact positivity and candidate size outcome')
        r, A = len(row['word']), sum(row['word'])
        P = [F(1, 2)**k for k in levels(row['word'])]
        Q = [a-b for a, b in zip(row['R'], shift_poly(row['R'], 1))]
        H = conv(P, Q)
        require(all(H[j*A % r] == 0 for j in range(row['L'])), 'positive candidate complete window')
        if name in ('band306_12', 'band306_24'):
            require(set(row['R']) <= {0, 1} and row['R'][-1] == 0,
                    'indicator antiderivative')
            require(set(Q) <= {-1, 0, 1} and sum(Q) == 0, 'restricted signed repair')
            require(sum(row['R']) == (1 if row['L'] == 12 else 10), 'exact restricted weights')
    for name, row in inputs['mandatory'].items():
        word = json.loads((ASSETS/(name+'.json')).read_text())['word']
        i = row['source_rotation']
        word = word[i:]+word[:i]
        result = verify_positive_gap(word, row['R'])
        require(result['order_condition'] and result['certificate'], 'mandatory positive-gap certificate')
        require(F(result['Q_l1']) == (3089 if name == 'wide_word' else 493), 'quoted positive-filter norms')
        Q = [a-b for a, b in zip(row['R'], shift_poly(row['R'], 1))]
        require(Q == row['Q'], 'retained cumulative vector')
        P = [F(1, 2)**k for k in levels(word)]
        H = conv(P, Q)
        r, A = len(word), sum(word)
        require(all(H[j*A % r] == 0 for j in range(row['window'])), 'mandatory positive window')
        D, C = numerators(word)
        require(math.gcd(D, C[0]) == (1 if name == 'wide_word' else 929), 'full mandatory gcd')
        N, _, _ = compression(H, A)
        red = radix(N.numerator)[-1]
        if name == 'wide_word':
            require(16555*D < 100000*red < 16556*D, 'wide exact ratio bracket')
        else:
            require(8285*D < 100000000*red < 8286*D, 'prime exact ratio bracket')
    for word, m, offset in (([1, 1, 3], 3, 1), ([1, 2], 3, -1),
                             ([1, 1, 1, 2, 1, 1, 4], 3, -1),
                             ([1, 1, 5], 5, 1), ([1, 3, 3], 5, 1)):
        verify_positive_gap(word, [1]+[0]*(len(word)-1), m, offset)
    # A positive odd cleared gap vector does not preserve the native input.
    G = [F(7, 10), F(11, 10), F(13, 10)]
    native = [int(10*G[q]) for q in (0, 2, 1)]
    forcing = [2**a*native[(j+1) % 3]-3*native[j]
               for j, a in enumerate((1, 2, 2))]
    require(forcing == [5, 5, -5], 'cleared gaps do not have unit forcing')
    print('  39 positive candidates and both mandatory positive filters', flush=True)


def cone_obstructions():
    inputs = json.loads((ASSETS/'green_filters.json').read_text())
    for key in ('eight_time_dual', 'ten_time_dual'):
        row = inputs[key]
        word = row['word']
        r, A = len(word), sum(word)
        P = [F(1, 2)**k for k in levels(word)]
        f = [a-b for a, b in zip(P, shift_poly(P, 1))]
        K = [[4*f[(q-j) % r]*(F(1, 2) if q < j else 1) for j in range(r)]
             for q in [i*A % r for i in range(row['L'])]]
        require(all(v.denominator == 1 for line in K for v in line), 'exact integer dual matrix')
        dots = [sum(line[j]*a for line, a in zip(K, row['dual'])) for j in range(r)]
        require(dots == row['dual_dots'] and min(dots) > 0, 'strict cone separating functional')
        D, C = numerators(word)
        require(D == 5077565 and math.gcd(D, C[0]) < D, 'proper-denominator obstruction scope')
    columns = [tuple(2+2*((j >> i) & 1) for i in range(4)) for j in range(16)]
    buckets = {}
    for subset in itertools.combinations(range(16), 2):
        key = tuple(sum(columns[j][i] for j in subset) for i in range(4))
        buckets.setdefault(key, []).append(subset)
    collisions = 0
    for group in buckets.values():
        for a, b in itertools.combinations(group, 2):
            require(sum(a) == sum(b), 'bit rows retain sum of indices')
            require(not all(x <= y for x, y in zip(a, b)) and
                    not all(y <= x for x, y in zip(a, b)), 'no distinct comparable collision')
            collisions += 1
    require(len(buckets) == 65 and collisions == 100, 'complete abstract count-only counterexample')


def tests():
    return [
        ('two-run and period-two complete closures', sparse_replay),
        ('positive-gap filters, cost examples and controls', positive_replay),
        ('exact cone and count-only obstructions', cone_obstructions),
        ('Green numerator identities, complete witnesses and linear-norm constants', green_replay),
    ]
