"""Exact raw-word decoder and bounded coarse-versus-word clock tests."""
import json, math, itertools, time
from pathlib import Path
from paths import HERE as P, ASSETS
from checks import require as need

def toll(word):
    A=0; o=0
    for g,b in enumerate(word):
        if b: A*=3; o+=1
        else: A+=1<<g
    return o,A

def decode(G,o,A):
    mod=1<<G; y=(-A*pow(3**o,-1,mod))%mod; word=[]
    for _ in range(G):
        b=1-(y&1); word.append(b)
        y=3*y//2 if b else (y+1)//2
    return word if toll(word)==(o,A) else None

seen={}; total=0
for G in range(1,11):
    words=[[0]] if G==1 else ([0,*mid,0] for mid in itertools.product((0,1),repeat=G-2))
    for w in words:
        o,A=toll(w); key=(G,o,A)
        need(key not in seen,'injective complete-word code')
        seen[key]=w; need(decode(G,o,A)==w,'exact complete-word recovery'); total+=1
need(decode(3,0,5) is None,'coarse toll need not be a word')

seq=json.loads((ASSETS/'slow_clock_path.json').read_text())['sequence']
compatible=[]
for e in seq[:16]:
    D,K,A=e['D'],e['K'],int(e['C']); choices=[]
    for G in range(1,min(K,A.bit_length()+1)):
        dn=K-G
        if 2*G>=3*dn: continue
        for o in range(min(G,D)):
            if 3**o>A or A>=3**o*(1<<(G-o)): continue
            w=decode(G,o,A)
            if w is not None and w[0]==w[-1]==0:
                choices.append(dict(d=D-o,dn=dn,G=G,o=o,word=''.join(map(str,w))))
    compatible.append(choices)
need(2**(seq[0]['K']-seq[1]['D']-1)>int(seq[0]['C']), 'first join violates raw last-even charge')

false_tolls=[]
for s in (3,5,10,20,50):
    G,o,A=3,0,5; K=s+3
    M=((1<<K)-A)*pow(3**s,-1,1<<(K+1))%(1<<(K+1))
    if M%3==0: M+=1<<(K+1)
    n,r=divmod(3**s*M+A,1<<K)
    need(r==0 and math.gcd(M*n*A,6)==1,'ordinary coarse edge')
    need(2*G<3*s and A>=3**o and A>=1<<(G-1) and A<3**o*(1<<(G-o)), 'all coarse toll and clearance guards')
    need(A**1000<=1<<(951*K),'deep coarse floor')
    need(decode(G,o,A) is None,'no complete stretch for fake toll')
    false_tolls.append(dict(s=s,M=str(M),n=str(n)))


def search(exact,steps=48,W=8):
    # w,m,d,N,D_total,H_total,edges
    beam=[(0.,1,9,0,0,0,[])]; last=[]; dead=None
    for i in range(steps):
        dmin=5+(i+1).bit_length()-1; candidates=[]
        for weight,m,d,N,E,H,es in beam:
            for dn in range(dmin,dmin+7):
                for G in range(1,(3*dn-1)//2+1):
                    if 3*dn>5*d+2*G: continue
                    K=G+dn; mod=1<<(K+1)
                    for o in range(G):
                        D=d+o; C=((1<<K)-3**D*m)%mod
                        if not C or C<max(3**o,1<<(G-1)) or C>=3**o*(1<<(G-o)): continue
                        n=(3**D*m+C)>>K
                        if n*(1<<(N+K))>3**(N+K+9): continue
                        word=decode(G,o,C) if exact else None
                        if exact:
                            if word is None or word[0]!=0 or word[-1]!=0: continue
                            j=0; good=True
                            while j<G:
                                if word[j]==0: j+=1; continue
                                start=j
                                while j<G and word[j]: j+=1
                                if 3*(j-start)-2*start>=3*dn-2*G: good=False; break
                            if not good: continue
                        score=weight+.99*K-math.log2(C)
                        edge=dict(d=d,dn=dn,D=D,K=K,G=G,o=o,C=str(C))
                        candidates.append((score,n,dn,N+K,E+D,H+G-o,es+[edge]))
        candidates.sort(key=lambda st:-st[0]); beam=[]; seen_states=set()
        for st in candidates:
            key=st[1:6]
            if key not in seen_states:
                seen_states.add(key); beam.append(st)
                if len(beam)==W: break
        if not beam: dead=i; break
        last=beam
    if not last: return dict(exact=exact,edges=0,dead_at=dead)
    weight,m,d,N,E,H,es=last[0]
    need(E==N+9-d-H,'full clock transport')
    cur=1; depth=9; nclock=0; invalid=0
    for edge in es:
        C=int(edge['C']); G=edge['G']; o=edge['o']; D=edge['D']; K=edge['K']; dn=edge['dn']
        need(edge['d']==depth and D==depth+o and K==G+dn,'same incoming/outgoing depth')
        n,r=divmod(3**D*cur+C,1<<K)
        need(r==0 and cur>0 and n>0 and cur%2==n%2==1,'exact odd banks')
        need(C>=3**o and C>=1<<(G-1) and C<3**o*(1<<(G-o)),'all complete toll envelopes')
        need(2*G<3*dn and 3*dn<=5*depth+2*G,'two anchor score guards')
        need(C**1000<=1<<(951*K),'pointwise floor')
        nclock+=K
        need(n*(1<<nclock)<=3**(nclock+9),'one-source growth envelope')
        word=decode(G,o,C)
        if word is None or word[0]!=0 or word[-1]!=0: invalid+=1
        if exact:
            need(word is not None and word[0]==word[-1]==0,'actual word retained')
            y=3**depth*cur
            for b in word:
                need(b==1-(y&1),'actual parity during complete stretch')
                y=3*y//2 if b else (y+1)//2
            need(y==n<<dn,'actual arrival depth')
        cur=n; depth=dn
    need(not exact or invalid==0,'all exact-mode edges words')
    return dict(exact=exact,edges=len(es),dead_at=dead,N=N,D=E,H=H,endpoint_depth=d,bank_bits=m.bit_length(),nonword_edges=invalid,sequence=es)

def realizer(word):
    r=y=odd=0
    for j,b in enumerate(word):
        if y%2 != b:
            r+=1<<j; y+=3**odd
        if b: y=(3*y+1)//2; odd+=1
        else: y//=2
    return r if r else 1<<len(word)


def word_controls():
    rows=[]
    for kind in ('regular','burst'):
        count=16
        ds=list(range(5,6+count)) if kind=='regular' else [7+6*i for i in range(count+1)]
        stretches=[[0]]*count if kind=='regular' else [[0]+[1,1,0]*((ds[i+1]-1)//3) for i in range(count)]
        full=[]
        for d,st in zip(ds,stretches+[[0]]): full += [1]*d+st
        x=realizer(full); M=(x+1)>>ds[0]
        need(x+1==M<<ds[0] and M%2==1,'one positive original source')
        m=M; N=E=H=0; prefix_rows=[]
        for i,st in enumerate(stretches):
            d,dn=ds[i:i+2]; G=len(st); o,A=toll(st); K=G+dn; D=d+o
            need(decode(G,o,A)==st,'complete regular/burst decoding')
            n,r=divmod(3**D*m+A,1<<K)
            need(r==0 and n>0 and n%2==1,'one-source exact regular/burst banks')
            y=3**d*m
            for b in st:
                need(b==1-(y&1),'actual regular/burst letter')
                y=3*y//2 if b else (y+1)//2
            need(y==n<<dn,'actual regular/burst endpoint')
            need(2*G<3*dn and 3*dn<=5*d+2*G,'regular/burst anchor score guards')
            need(A**1000<=1<<(951*K),'regular/burst floor')
            N+=K; E+=D; H+=G-o; m=n
            need(E==N+ds[0]-dn-H,'regular/burst exact clock transport')
            need(n*(1<<N)<=M*3**(N+ds[0]),'paid original-source envelope')
            if i+1 in (4,8,16):
                prefix_rows.append(dict(edges=i+1,N=N,D=E,H=H,bank_bits=m.bit_length()))
        rows.append(dict(kind=kind,source_bits=M.bit_length(),prefixes=prefix_rows))
    need(decode(1,0,1)==[0] and (3**3+1)//4==7,'seed seven admissible root')
    return rows


def exponent_base2_mod3(target,n):
    e=0 if target%3==1 else 1; modulus=3; order=2
    for _ in range(1,n):
        modulus*=3
        options=[e+j*order for j in range(3) if pow(2,e+j*order,modulus)==target%modulus]
        need(len(options)==1,'unique elementary ternary exponent lift')
        e=options[0]; order*=3
    return e,order


def monotone_controls():
    rows=[]
    for s in (3,4,5,6):
        q=3**s; b=1<<(s+1); modulus=q*q
        target=(q*pow(b,-1,modulus)-1)%modulus
        G,order=exponent_base2_mod3(target,2*s)
        while True:
            if G>=3:
                power=1<<G
                M,r=divmod(b*(power+1)-q,modulus)
                if r==0 and M>0 and M%3: break
            G+=order
        n=(q*M+1)//b
        need(q*M+1==b*n and math.gcd(M*n,6)==1,'primitive actual unit-toll edge')
        need(q*n-1==power and n>M,'expanding edge with terminating tail')
        x=(M<<s)-1
        for _ in range(s):
            need(x%2==1,'first depth s'); x=(3*x+1)//2
        need(x==q*M-1 and x%2==0,'first exact exit')
        x//=2
        need(x==(n<<s)-1,'one actual even stretch')
        for _ in range(s):
            need(x%2==1,'second depth s'); x=(3*x+1)//2
        need(x==power,'actual power-of-two terminal exit')
        # Future maximal scores: the second anchor, then the final 1-cycle.
        next_score=s-2; tail_score=3-2*(2*s+1+G)
        need(3*s>next_score>-2*s and next_score>tail_score,'both anchors globally pd in terminating control')
        # n/M < 3^s/2^s, so e > .99(s+1)-.01(a*s-s).
        need(n*(1<<s)<q*M,'exact uniform bank-ratio upper bound')
        rows.append(dict(s=s,K=s+1,terminal_halvings=G,source_bits=M.bit_length(),endpoint_bits=n.bit_length(),coefficient_one=True))
    return rows


def replay_coarse():
    data=json.loads((ASSETS/'coarse_clock_path.json').read_text())
    es=data['sequence']; cur=data['source']; depth=data['depth']; N=E=H=invalid=0
    need(cur==1 and depth==9 and len(es)==48,'coarse certificate domain')
    for edge in es:
        C=int(edge['C']); G=edge['G']; o=edge['o']; D=edge['D']; K=edge['K']; dn=edge['dn']
        need(edge['d']==depth and D==depth+o and K==G+dn,'shared raw depth')
        n,r=divmod(3**D*cur+C,1<<K)
        need(r==0 and cur>0 and n>0 and cur%2==n%2==1,'ordinary odd coarse banks')
        need(C>=3**o and C>=1<<(G-1) and C<3**o*(1<<(G-o)),'complete toll envelopes')
        need(2*G<3*dn and 3*dn<=5*depth+2*G,'scalar anchor guards')
        need(C**1000<=1<<(951*K),'coarse pointwise floor')
        N+=K; E+=D; H+=G-o
        need(n*(1<<N)<=3**(N+9),'same-source coarse growth')
        word=decode(G,o,C)
        invalid+=int(word is None or word[0]!=0 or word[-1]!=0)
        cur=n; depth=dn
    need(E==N+9-depth-H and invalid==48,'transport and all nonword edges')
    return dict(exact=False,edges=48,N=N,D=E,H=H,endpoint_depth=depth,bank_bits=cur.bit_length(),nonword_edges=invalid)
rows=[replay_coarse(),search(True,steps=1)]
need(total==512 and rows[1]["edges"]==0,"decoder coverage and exact first-edge box")
actual_controls=word_controls(); monotone=monotone_controls()
report=dict(decoded_complete_words=total,slow_path_first16_options=compatible,false_toll_controls=false_tolls,clock_searches=rows,actual_word_controls=actual_controls,monotone_potential_controls=monotone)
(P/'word_clock.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(dict(decoded_complete_words=total,slow_path_first16_option_counts=list(map(len,compatible)),false_toll_depths=[r['s'] for r in false_tolls],clock_searches=[{k:v for k,v in r.items() if k!='sequence'} for r in rows],actual_word_controls=actual_controls,monotone_potential_controls=monotone)),flush=True)
