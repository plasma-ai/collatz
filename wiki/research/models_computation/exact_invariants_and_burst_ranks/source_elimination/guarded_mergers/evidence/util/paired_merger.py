"""Fresh exact replay and an affine certificate for the t* payer.

No giant ordinary integer is expanded; no cached success is an input.
The finite words are recomputed from the declared ordinary exponent.
"""
from pathlib import Path
import json
from collections import Counter

OUT=Path(__file__).resolve().parent.parent / "output"
checks=0
def need(p,msg):
    global checks
    checks+=1
    if not p:raise RuntimeError(msg)

def orbit_to(n,target):
    word=[];seen=set()
    while n!=target:
        need(n not in seen and len(word)<10000,'finite anchor resolves at target')
        seen.add(n)
        odd=n&1;word.append('O' if odd else 'E')
        n=(3*n+1)//2 if odd else n//2
    return ''.join(word)

def affine(word):
    A,B,D=1,0,1
    for e in word:
        if e=='O':A*=3;B=3*B+D
        D*=2
    return A,B,D

def residue_v(t,K):
    mod=1<<(K+3942)
    base=pow(3,243*(1<<3940),mod)
    raw=pow(base,t,mod)-1
    need(raw%(1<<3942)==0,'whole binary lift divisor')
    grouped=(pow(3,2479,1<<K)*(raw>>3942))% (1<<K)
    direct=(pow(3,2479,1<<K)*((pow(3,243*(1<<3940)*t,mod)-1)>>3942))% (1<<K)
    need(grouped==direct,'separately grouped exponent computation')
    return grouped

def native_word(x,L):
    w=[]
    for _ in range(L):
        odd=x&1;w.append('O' if odd else 'E')
        x=(3*x+1)//2 if odd else x//2
    return ''.join(w)

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    t=7429+(1<<2048);L=3417
    Delta=243*(1<<3940)*t;N=527+Delta
    need(N%486==41,'ordinary original numerator divisible by729')
    need((512*pow(2,N,729)-1129)%729==0,'independent whole ternary guard')
    need(295*(1<<526)>400,'p<n for every N>=527')
    U='OOOOEOOOEE';need(affine(U)==(2187,2363,1024),'finite original prefix triple')
    f=orbit_to(3**527-1,8);g=orbit_to(3**526-1,8)
    need((len(f),f.count('O'))==(3877,1921),'source anchor native word')
    need((len(g),g.count('O'))==(3939,1961),'paid anchor native word')
    ff=f+'EEE'+'OE'*31;gg=g+'EEE'
    need(len(ff)==len(gg)==3942,'both complete lift clocks')
    af,bf,df=affine(ff);ag,bg,dg=affine(gg)
    need(af*(3**527-1)+bf==df,'source base ends1')
    need(ag*(3**526-1)+bg==dg,'head base ends1')
    need(af*3**527==3**2479 and ag*3**526==3**2487,'both lifted coefficients')
    v=residue_v(t,L+1)
    need(v%2==1,'odd actual lifted unit')
    w=native_word(1+v,L);z=native_word(1+6561*v,L)
    A,B,D=affine(w);C,F,E=affine(z)
    need((len(w),w.count('O'),len(z),z.count('O'))==(3417,1692,3417,1684),'new native word counts')
    need(A==6561*C and A+B==C+F and D==E,'exact affine equality for every parameter')
    rs=(-B*pow(A,-1,D))%D
    rh=(-F*pow(C,-1,E))%E
    source_v=(rs-1)%D;head_v=((rh-1)*pow(6561,-1,D))%D
    need(source_v==head_v==v%D,'two full native cylinders agree')
    # The final closure has a small exact native explanation, separately
    # from the long certificate that reaches its guard.
    need(w[-4:]=='EOEO' and z[-4:]=='OOEE','four-letter closure words')
    ax,bx,dx=affine(w[:-4]); ay,by,dy=affine(z[:-4])
    need(ax==6561*ay and ay+by-ax-bx==dx and dx==dy,'penultimate pair differs by one')
    need(((ax*(1+v)+bx)//dx)%16==2,'penultimate source native residue')
    # EOEO(x)-OOEE(x+1) for odd multiplier a and additive b is
    # (b*(a+6)-a*a)/16. The required identity distinguishes both controls.
    need(1*(3+6)-3*3==0,'plus-one local merger identity')
    need((-1)*(3+6)-3*3!=0 and 1*(5+6)-5*5!=0,'both control identities fail')
    aa,bb,cc,dd=1,1,6561,1
    returns=[]
    for j,(se,he) in enumerate(zip(w,z),1):
        if se=='O': aa*=3;bb=3*bb+2**(j-1)
        if he=='O': cc*=3;dd=3*dd+2**(j-1)
        if aa==cc:
            need((dd-bb)%2**j==0,'equal-slope difference is an integer')
            returns.append([j,(dd-bb)//2**j])
    earlier_v=residue_v(7429,L+1)
    need((v-earlier_v)%(1<<2048)==0 and (v-earlier_v)%(1<<2049)!=0,'the two ordinary originals separate at the next bit')
    w0=native_word(1+earlier_v,L);z0=native_word(1+6561*earlier_v,L)
    need(w[:2048]==w0[:2048] and w[2048]!=w0[2048],'source history first distinguishes t* at bit2049')
    need(z[:2048]==z0[:2048] and z[2048]!=z0[2048],'head history first distinguishes t* at bit2049')
    result={'t_formula':'7429+2^2048','L':L,'source_odd':1692,'head_odd':1684,
        'source_word':w,'head_word':z,'source_word_sha':None,
        'native_v_residue':str(source_v),'modulus_exponent':L,
        'identity':'3^1692=6561*3^1684; 3^1692+B_source=3^1684+B_head',
        'B_source':str(B),'B_head':str(F),
        'common_constant_numerator':str(A+B),
        'source_clock':'N+7368','donor_clock':'N+7358',
        'equal_slope_returns':returns,
        'last_cell':{'relative_clock':3413,'head_minus_source':1,'source_mod16':2,
                     'source_word':'EOEO','head_word':'OOEE'},
        'donor':'2^(N-1)-1','source':'(512*2^N-1129)/729',
        'guard':'t positive, t=7429+2^2048 mod 2^3417',
        'scope':'exact guarded infinite family; no claim all positive odd t or all originals',
        'checks':checks}
    result.pop('source_word_sha')
    witness_path=Path(__file__).resolve().parent.parent/'assets'/'merger_words.json'
    witness=json.loads(witness_path.read_text())
    for key,value in witness.items():
        need(result[key]==value,'retained native witness matches fresh reconstruction: '+key)
    result['checks']=checks
    (OUT/'pair_certificate.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k in ['L','source_odd','head_odd','source_clock','donor_clock','guard','scope','checks']}))

if __name__=='__main__':main()
