"""Exact author experiments; no claim of universal admission."""
import json
from fractions import Fraction as F

from .common import center_asset, need

def native_prefix(x,A=1,B=1,K=512,m=3,c=1):
    # endpoint (A*v+B)/D, with v fixed modulo 2^K
    D=1; rows=[]; word=[]
    for i in range(K+1):
        rows.append((A,B,D,F(D-B,A),F(D,A)))
        if i==K: break
        if x&1:
            word.append('O'); x=(m*x+c)//2; A*=m; B=m*B+c*D
        else:
            word.append('E'); x//=2
        D*=2
    return rows,''.join(word)

def residue(t,K,h=3940):
    delta=243*(1<<h)*t
    W=(pow(3,delta,1<<(h+2+K))-1)>>(h+2)
    return pow(3,2479,1<<K)*W%(1<<K)

def affine_word(word,m=3,c=1):
    A,B,D=1,0,1
    for a in word:
        if a=='O': A*=m; B=m*B+c*D
        D*=2
    return A,B,D

def apply(x,word,m=3,c=1):
    for a in word:
        need((x&1)==(a=='O'),f'wrong parity at {x} in {word}')
        x=(m*x+c)//2 if a=='O' else x//2
    return x

def entrance_replay():
    """Reconstruct the finite entrance and lift it with an integral symbol W.

    A pair (a,b) means a*W+b for every integer W. Even a lets the
    baseline b determine native parity, so the complete finite-word lift
    is checked without expanding the enormous actual power 3**Delta.
    """
    prefix='OOOOEOOOEE'
    A,B,D=affine_word(prefix)
    need((A,B,D)==(2187,2363,1024),'ten-letter source entrance triple')
    need(F(A*512,729*D)==F(3,2)
         and F(729*B-1129*A,729*D)==-1,
         'source entrance maps original to 3*2**(N-1)-1')
    delta=243*(1<<3940)*7429
    N=527+delta
    modulus=729*1024
    numerator=(512*pow(2,N,modulus)-1129)%modulus
    need(numerator%729==0,'modular ordinary entrance integrality')
    ordinary_residue=numerator//729
    need(ordinary_residue%2==1,'modular ordinary entrance is odd')
    apply(ordinary_residue,prefix)
    need(N%486==527%486 and pow(2,486,729)==1,
         'exact exponent congruence for ordinary original')

    lifted=[]
    for seed,length,odd_count,expected_coefficient in [
            (527,3877,1921,3**2448*2**65),
            (526,3939,1961,3**2487*2**3)]:
        baseline=3**seed-1
        x=baseline
        letters=[]
        for _ in range(length):
            need(x!=8,'finite entrance has no earlier arrival at eight')
            letter='O' if x%2 else 'E'
            letters.append(letter)
            x=(3*x+1)//2 if letter=='O' else x//2
        word=''.join(letters)
        need((len(word),word.count('O'),x)==(length,odd_count,8),
             f'exact native S_{seed} entrance length, odd count and endpoint')
        a,b,d=affine_word(word)
        need(a==3**odd_count and d==2**length
             and a*baseline+b==8*d,
             f'S_{seed} affine word independently reaches eight')
        coefficient=3**seed*2**3942
        constant=baseline
        for letter in word:
            need(coefficient%2==0 and (constant%2==1)==(letter=='O'),
                 f'S_{seed} lifted word native for every integral W')
            if letter=='O':
                coefficient=3*coefficient//2
                constant=(3*constant+1)//2
            else:
                coefficient//=2
                constant//=2
        need((coefficient,constant)==(expected_coefficient,8),
             f'S_{seed} exact lifted endpoint coefficient')
        need(F(a*3**seed*2**3942,d)==expected_coefficient,
             f'S_{seed} lifted coefficient agrees with affine word')
        before_eee=coefficient
        for _ in range(3):
            need(coefficient%2==0 and constant%2==0,
                 f'S_{seed} three even letters native for integral W')
            coefficient//=2
            constant//=2
        need(constant==1,'three even letters normalize constant to one')
        after_eee=coefficient
        if seed==527:
            need(coefficient==3**2448*2**62,'source after EEE coefficient')
            for _ in range(31):
                need(constant==1 and coefficient%4==0,
                     'source OE block native for every integral W')
                coefficient=3*coefficient//4
            need(coefficient==3**2479,'31 source OE blocks give v coefficient')
            total=length+3+2*31
        else:
            need(coefficient==3**2487,'head after EEE coefficient')
            total=length+3
        need(total==3942,'both finite S-value entrance lengths equal 3942')
        lifted.append({'seed_power':seed,'word':word,'length':length,
                       'odd_count':odd_count,'endpoint':8,
                       'lifted_coefficient':str(before_eee),
                       'after_EEE_coefficient':str(after_eee),
                       'normalized_coefficient':str(coefficient),
                       'total_letters_from_S':total})
    need(int(lifted[1]['normalized_coefficient'])
         ==6561*int(lifted[0]['normalized_coefficient']),
         'exact rho8 displacement ratio')
    need(len(prefix)-1+3942==3951 and -1+3942==3941,
         'full original source and paid-head clock offsets')
    return {'prefix':prefix,'prefix_affine':[A,B,D],
            'native_lifts':lifted,'full_clock_offsets':[3951,3941]}

def replay():
    entrance=entrance_replay()
    W='11011111010110111011110100111011011111100111100010101000100'.translate(str.maketrans('10','OE'))
    A,B,D=affine_word(W)
    need((len(W),W.count('O'),apply(27,W))==(59,37,23),'59-to-1 literal witness')
    a=F(A*2**59,D); b=F(A*27+B,D)
    need((a,b)==(3**37,23),'source affine')
    ah=3**37; bh=23
    need(F(1-b,a)==F(-22,3**37) and F(1,a)==F(1,3**37),'source signature')
    need((a,b)==(ah,bh),'signature merger')
    need(2**59>2*3**36,'full original slope price')
    for k in [0,2,3,5,6,8,17]:
        need(apply(27+2**59*k,W)==apply(15+2*3**36*k,'O'),'lift parity')
    asset=json.loads(center_asset().read_text())
    need((asset['asymmetric_trace']['h'], asset['asymmetric_trace']['t'], asset['asymmetric_trace']['length']) == (3940, 7429, 512), 'retained trace parameter coverage')
    need(len(asset['asymmetric_trace']['steps']) == 8, 'eight retained decreasing returns')
    v=residue(7429,512)
    need(v==asset['asymmetric_trace']['v_mod'],'same ordinary source residue')
    l,lw=native_prefix(1+v,K=512)
    r,rw=native_prefix(1+6561*v,6561,1,K=512)
    prev=(1,1,1)
    for row in asset['asymmetric_trace']['steps']:
        i,j=row['source_clock'],row['head_clock']
        need(list(l[i][:3])==row['source_affine'],'stored source triple')
        need(list(r[j][:3])==row['head_affine'],'stored head triple')
        need(l[i][3]==r[j][3],'exact common root')
        slope=F(l[i][0],l[i][2])-F(prev[0],prev[2])
        offset=F(l[i][1],l[i][2])-F(prev[1],prev[2])
        need(slope<=0 and slope*3**2479+offset<0,'uniform source decrease')
        prev=l[i][:3]
    need(l[298][3]==r[298][3] and l[298][4]/r[298][4]==9,'rho2 normalization')
    need(rw[294:298]=='OEOE','normalization native')
    # Signature recurrence independently compared with affine data.
    for side,word in [(l,lw),(r,rw)]:
        for i,ch in enumerate(word):
            rt,q=side[i][3:]
            expected=(rt+q,2*q) if ch=='E' else (rt-2*q/3,2*q/3)
            need(expected==side[i+1][3:],'signature update')
    need(apply(63,'OOOOOOEE')==apply(31,'OOOOOEO')==182,'R64 guard')
    need(apply(319,'OO')==apply(111,'OOOOEOOEOO')==719,'nonpower numerical merger')
    for m,c,start in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17)]:
        x=start; word=''; states=[]
        while x not in states:
            states.append(x); ch='O' if x&1 else 'E'; word+=ch
            x=(m*x+c)//2 if ch=='O' else x//2
        need(x==start and min(states)==start,'native control minimum')
        rows,_=native_prefix(start,1,start-1,K=len(word),m=m,c=c)
        for i,ch in enumerate(word):
            rt,q=rows[i][3:]
            e=(rt+q,2*q) if ch=='E' else (rt-F(m+c-2,m)*q,F(2,m)*q)
            need(e==rows[i+1][3:],'control signature update')
    return {'replay':'passed','ordinary_source':'h3940,t7429','retained_decreases':8,
            'normalized_clocks':[298,298],'ordinary_entrance':entrance}

def trace(K,t=7429,start=298):
    v=residue(t,K)
    left,lw=native_prefix(1+v,K=K)
    right,rw=native_prefix(1+6561*v,6561,1,K=K)
    idx={}
    for j in range(start,K+1): idx.setdefault(right[j][3],[]).append(j)
    old=start; hj=start; hits=[]; lower=3**2479
    for i in range(start+1,K+1):
        js=[j for j in idx.get(left[i][3],[]) if j>=hj]
        if not js: continue
        j=min(js)
        a,b,d=left[i][:3]; oa,ob,od=left[old][:3]
        sl=F(a,d)-F(oa,od); off=F(b,d)-F(ob,od)
        down=(sl<=0 and sl*lower+off<0)
        ratio=left[i][4]/right[j][4]
        row={'i':i,'j':j,'ratio':str(ratio),'down':down,'source_word':lw[old:i],'head_word':rw[hj:j],
             'source_global':list(left[i][:3]),'head_global':list(right[j][:3]),'common_root':str(left[i][3])}
        if down:
            hits.append(row); old=i; hj=j
    post_end=[[i,j] for i in range(old+1,K+1) for j in idx.get(left[i][3],[]) if j>=hj]
    result={'K':K,'t':t,'start':start,'hits':hits,'end':[old,hj],
            'post_end_common_root_collisions':post_end,'same_actual_integer':True}
    return result
