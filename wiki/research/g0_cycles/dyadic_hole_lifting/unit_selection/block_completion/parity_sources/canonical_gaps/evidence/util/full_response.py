"""Exact extrema over every free PS block, with label and prime-cylinder blocks fixed."""
import sys,json,math
from pathlib import Path
from itertools import permutations
import gmpy2 as g
from gmpy2 import mpz,mpq
sys.path.insert(0,str(Path(__file__).resolve().parent))
from branch_census import src,need,BASE,OUT
from forms import canonical,val,strip

def ab(word):
    b=mpz(0);a=0
    for w in word:b=3*b+(mpz(1)<<a);a+=w
    return mpz(3)**len(word),mpz(1)<<a,b

def run(K,E,seed,lab1,lab2):
    s=src(K,E,seed,80);w=s['w'];D=s['D'];n=s['n'];rho=mpq(mpz(3)**K,mpz(1)<<E)
    cs=[canonical(s,lab1),canonical(s,lab2)];T=[sum((c*n[t] for t,c in z.items()),mpz(0)) for z in cs]
    st=[(val(t,2),val(t,3)) for t in T];us=[mpq(1 if t>0 else -1,(mpz(1)<<a)*mpz(3)**b) for t,(a,b) in zip(T,st)]
    gam={t:us[0]*cs[0].get(t,0)-us[1]*cs[1].get(t,0) for t in set(cs[0])|set(cs[1])};gam={t:c for t,c in gam.items() if c}
    A=[0]
    for a in w:A.append(A[-1]+a)
    P={t:mpq(mpz(3)**t,mpz(1)<<A[t]) for t in gam};R=sum((gam[t]*P[t] for t in gam),mpq(0))
    Z0=us[0]*mpq(T[0],D)-us[1]*mpq(T[1],D)
    close=E%6 or 6;ss=(E-close)//6;mc=(K-1)//2-ss;md=ss-mc
    blocks=[];at={}
    for i in range(mc):blocks.append((4*i,4*i+4,'c'))
    for i in range(md):blocks.append((4*mc+2*i,4*mc+2*i+2,'d'))
    blocks.append((K-1,K,'z'))
    for j,(a,b,_) in enumerate(blocks):
        for t in range(a,b):at[t]=j
    options={}
    for kind,word in [('c',[1,1,1,3]),('d',[2,4]),('z',[close])]:
        options[kind]=sorted((ab(p)[2],tuple(p)) for p in set(permutations(word)))
    reports=[]
    for condition in ['label_blocks','prime_cylinders','stable_recipe']:
        fixed={at[t] for t in gam}|{len(blocks)-1}
        if condition in ['prime_cylinders','stable_recipe']:
            b2=max(a for a,b in st)+1;b3=max(b for a,b in st)+1
            for t in gam:
                total=0;k=t
                while total<b2:
                    fixed.add(at[k%K]);total+=w[k%K];k+=1
                for k in range(t-b3,t):fixed.add(at[k%K])
        if condition=='stable_recipe':
            fixed.update(range(32));fixed.update(range(mc+md-8,mc+md))
        recipe_certificate=None
        if condition=='stable_recipe':
            state_extrema=[];height_extrema=[];form_extrema=[]
            for opt in [0,-1]:
                ww=list(w)
                for j,(aa,bb,kind) in enumerate(blocks):
                    if j not in fixed:ww[aa:bb]=options[kind][opt][1]
                S=mpz(0);ex=0
                for a in ww:S=3*S+(mpz(1)<<ex);ex+=a
                nn=[S]
                for a in ww[:80]:
                    zz=3*nn[-1]+D;need(zz%(1<<a)==0,'state extremum row');nn.append(zz>>a)
                hh=[]
                for xx in nn:
                    h=xx.bit_length()-D.bit_length()
                    if (xx<D<<h) if h>=0 else (xx<<-h<D):h-=1
                    hh.append(h)
                labs=sorted(set(lab1)|set(lab2));height_extrema.append([hh[t] for t in labs])
                form_extrema.append([sum((c*nn[t] for t,c in z.items()),mpz(0)) for z in cs])
                state_extrema.append(float(g.log2(mpq(S,D))))
            need(height_extrema[0]==height_extrema[1],'all support heights fixed on whole cylinder')
            need(all((form_extrema[0][i]>0)==(T[i]>0)==(form_extrema[1][i]>0) for i in range(2)),'all signs fixed on whole cylinder')
            need(all(len(set(s['h'][t] for t in labs))>1 for labs in [lab1,lab2]),'no all-equal-height fallback')
            recipe_certificate=dict(support_heights=height_extrema[0],log2_x0_interval=state_extrema,all_original_forms_up_to_sign=True,all_branches=True,all_signs=True)
        intervals=[];j=0
        while j<len(blocks):
            if j in fixed:j+=1;continue
            a=j;kind=blocks[j][2]
            while j<len(blocks) and j not in fixed and blocks[j][2]==kind:j+=1
            intervals.append((a,j,kind))
        low=Z0;high=Z0;wlow=list(w);whigh=list(w);largest=mpq(0);details=[]
        for a,b,kind in intervals:
            lo,hi=blocks[a][0],blocks[b-1][1]
            TAIL=sum((gam[t]*P[t] for t in gam if t>=hi),mpq(0))
            q=TAIL+rho*R/(1-rho)
            nr,dr,_=ab(w[blocks[a][0]:blocks[a][1]]);r=mpq(nr,dr);m=b-a
            actual=mpz(0);power=mpz(1)
            for j in range(a,b):
                _,den,cc=ab(w[blocks[j][0]:blocks[j][1]]);need(den==dr,'same block denominator')
                actual=nr*actual+cc*power;power*=dr
            actual=mpq(actual,power);loopt,hiopt=options[kind][0],options[kind][-1]
            geom=(r**m-1)/(r-1);bmin=mpq(loopt[0],dr)*geom;bmax=mpq(hiopt[0],dr)*geom
            Pend=mpq(mpz(3)**hi,mpz(1)<<A[hi]);dl=q*(bmin-actual)/Pend;dh=q*(bmax-actual)/Pend
            if dl>dh:dl,dh=dh,dl;loopt,hiopt=hiopt,loopt
            low+=dl;high+=dh
            for j in range(a,b):
                aa,bb,_=blocks[j];wlow[aa:bb]=loopt[1];whigh[aa:bb]=hiopt[1]
            width=dh-dl;details.append(dict(blocks=[a,b],region=kind,width=float(width)))
            for end in [blocks[a][1],hi]:
                amp=abs(q)*mpq(options[kind][-1][0]-options[kind][0][0],dr)/mpq(mpz(3)**end,mpz(1)<<A[end]);largest=max(largest,amp)
        # Recompute both entire extremal literal sources. No derivative identity is assumed in this replay.
        extrema=[]
        for ww,expected in [(wlow,low),(whigh,high)]:
            S=mpz(0);a=0
            for z in ww:S=3*S+(mpz(1)<<a);a+=z
            nn=[S]
            for z in ww[:80]:
                nxt=3*nn[-1]+D;need(nxt%(1<<z)==0,'extremal literal row');nn.append(nxt>>z)
            TT=[sum((c*nn[t] for t,c in z.items()),mpz(0)) for z in cs]
            actualZ=us[0]*mpq(TT[0],D)-us[1]*mpq(TT[1],D)
            need(actualZ==expected,'whole-source extrema replay')
            same_branch=[(val(TT[i],2),val(TT[i],3))==st[i] and (TT[i]>0)==(T[i]>0) for i in range(2)]
            hh=[]
            for xx in nn:
                h=xx.bit_length()-D.bit_length()
                if (xx<D<<h) if h>=0 else (xx<<-h<D):h-=1
                hh.append(h)
            ss={'n':nn,'h':hh};same_forms=[canonical(ss,labs)==c for labs,c in zip([lab1,lab2],cs)]
            if condition in ['prime_cylinders','stable_recipe']:need(all(same_branch),'fixed prime cylinders preserve exact branches at extremes')
            extrema.append(dict(same_branch=same_branch,same_original_forms=same_forms,log2_x0=float(g.log2(mpq(S,D)))))
        scale=10**9
        reports.append(dict(condition=condition,recipe_certificate=recipe_certificate,fixed_blocks=sorted(fixed),free_blocks=len(blocks)-len(fixed),lower_outward=str(mpq(g.floor(low*scale),scale)),upper_outward=str(mpq(g.ceil(high*scale),scale)),width=float(high-low),max_single_block_range=float(largest),all_inside_close_window=bool(-2<low<=high<2),zero_excluded=bool(low>0 or high<0),extrema=extrema,intervals=details))
    return dict(K=K,E=E,seed=seed,first=lab1,second=lab2,branches=st,Z0=float(Z0),tests=reports)
rows=[]
for a in [(190537,301994,1,[1,20,28],[7,38,51]),(190537,301994,5,[9,15,32],[10,12,28]),(15601,24727,29,[0,21,32],[0,22,25])]:
    r=run(*a);rows.append(r);print(json.dumps(r),flush=True)
(OUT/'full_response.json').write_text(json.dumps(rows,indent=1))
