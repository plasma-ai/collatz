"""Changed-count transport after the paid 2187 graph, with all guards.

Rational references are proof instruments, never substitute ordinary sources.
Each finite actual replay freezes its original bank and retains both coordinates.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import sys

from common import need
from arithmetic import full_depth
U=('11110111000','11110110100')
V=('11101110001','11011101010')
P,Q=2187,2048


def depth(z):
    return (z & -z).bit_length()-1


def aff(word):
    a,c=1,0
    for i,s in enumerate(word):
        if s=='1':
            a*=3
            c*=3
        else:
            c+=2**i
    return a,2**len(word),c


def residue(word):
    a,q,c=aff(word)
    return (-c*pow(a,-1,q))%q


def rational_word(y,n):
    word=''
    for _ in range(n):
        need(y.denominator%2==1,'complete two-adic integrality guard')
        odd_native=(y.numerator%2==0)
        s='1' if odd_native else '0'
        word+=s
        y=3*y/2 if odd_native else (y+1)/2
    return word,y


def literal(y,word):
    for s in word:
        need(y>1,'positive native source')
        need(int(y%2==0)==int(s),'complete native parity guard')
        y=3*y//2 if s=='1' else (y+1)//2
    return y


def edge(a,b,cur,nxt):
    x=residue(U[cur]+U[nxt])
    w,_=rational_word(a*x+b,11)
    # Both values of an additional guard bit give the same emitted block.
    w2,_=rational_word(a*(x+Q**2)+b,11)
    need(w==w2,'lookahead cylinder output is uniform')
    po,qo,co=aff(w)
    _,_,ci=aff(U[cur])
    an=a*F(po,P)
    bn=(po*b+co-an*ci)/Q
    need(an*(P*x+ci)/Q+bn==F(po*(a*x+b)+co,Q),'exact two-coordinate transport')
    need((bn.denominator & -bn.denominator) <= (an.denominator & -an.denominator),
         'fixed binary denominator; the full odd conductor is retained')
    return an,bn,w


def tails():
    out=[]
    for offset in range(11):
        edges=[]
        for i,j in product(range(2),repeat=2):
            w=(U[i]+U[j])[offset:offset+11]
            if w in V:
                edges.append((i,j,V.index(w)))
        cyclic=any(i==j for i,j,_ in edges) or (
            any(i==0 and j==1 for i,j,_ in edges) and any(i==1 and j==0 for i,j,_ in edges))
        out.append(dict(offset=offset,edges=edges,has_infinite_path=cyclic))
    return out


def tree(max_depth=14):
    B=F(2352,139)
    for alphabet,reference in ((U,-B),(V,(-B-752)/32)):
        for word in alphabet:
            y=reference
            for s in word:
                need(y<0,'negative target reference at every native phase')
                y=3*y/2 if s=='1' else (y+1)/2
            need(y<=reference,'common negative block super-solution')
    out=[]
    for cur in range(2):
        for j in range(1, (3 if cur==0 else 2)+1):
            a0=F(1,2**(5+j));b0=-752*a0
            active=[(a0,b0,cur,str(cur),0,0)]
            entries=[];returns=[];counts=[];max_states=0;joins=[]
            for k in range(1,max_depth+1):
                new=[]
                for a,b,c,code,defect,maxdepth in active:
                    for nxt in range(2):
                        an,bn,w=edge(a,b,c,nxt)
                        for r in range(12):
                            po,qo,co=aff(w[:r])
                            source_pair=(F(po,qo)*a,(po*b+co)/qo)
                            for target,tw,offset,ta,tb in (
                                    ('input',U[c]+U[nxt],5+j,F(1),F(0)),
                                    ('paid_H',V[c]+V[nxt],j,F(1,32),F(-752,32))):
                                pi,qi,ci=aff(tw[:r+offset])
                                target_pair=(F(pi,qi)*ta,(pi*tb+ci)/qi)
                                if source_pair==target_pair:
                                    joins.append(dict(depth=k-1,code=code+str(nxt),
                                                      source_clock=11*(k-1)+r,
                                                      target_clock=11*(k-1)+r+offset,target=target))
                        en=defect+w.count('1')-7
                        need(an==a0*F(3)**en,'actual odd-count defect')
                        state=dict(depth=k,code=code+str(nxt),a=str(an),b=str(bn),
                                   defect=en,output_word=w,reference=str(bn-B*an),
                                   odd_conductor=bn.denominator//(bn.denominator & -bn.denominator))
                        if (an,bn)==(a0,b0):
                            returns.append(state)
                        if bn>=B*an:
                            entries.append(state)
                        else:
                            new.append((an,bn,nxt,code+str(nxt),en,maxdepth))
                active=new
                max_states=max(max_states,len(active))
                counts.append(dict(depth=k,active=len(active),absorbed=len(entries)))
                if not active:
                    break
            out.append(dict(initial_label=cur,halving=j,counts=counts,
                            all_absorbed=not active,entries=entries,returns=returns,
                            uniform_unequal_clock_joins=joins,
                            max_active=max_states,remaining=[dict(a=str(a),b=str(b),cur=c,code=code,defect=e)
                                                           for a,b,c,code,e,_ in active[:12]]))
    return out


def actual_replays():
    patterns=('0'*24,'1'*24,'01'*12,'001011010111'*2)
    out=[]
    B=F(2352,139)
    for code in patterns:
        word=''.join(U[int(i)] for i in code)
        mod=2**len(word)
        z=residue(word)
        # The fixed native original x=z-1 is divisible by three.
        z+=mod*((1-z)*pow(mod,-1,3)%3)
        if z<=1:
            z+=3*mod
        Z=z
        y0=(z-752)//32
        need(32*y0==z-752 and y0>1,'same originally paid H source')
        bank={j:y0//2**j for j in range(depth(y0)+1)}
        need(all(y*2**j==y0 and y>1 for j,y in bank.items()),'positive original halving bank')
        states={j:(F(1,2**(5+j)),F(-752,2**(5+j))) for j in bank}
        sources=bank.copy();defects={j:0 for j in bank};deposits={j:F(y) for j,y in bank.items()}
        gains={j:F(1) for j in bank};input_gain=F(1);rows=[]
        for k in range(len(code)-1):
            cur,nxt=map(int,code[k:k+2])
            zn=literal(z,U[cur]);input_gain*=F(P,Q)
            for j in bank:
                a,b=states[j]
                an,bn,w=edge(a,b,cur,nxt)
                yn=literal(sources[j],w)
                po,qo,co=aff(w)
                gains[j]*=F(po,qo)
                completion=F(yn)/gains[j]
                need(completion>=deposits[j],'positive full original completion')
                need(yn==an*zn+bn,'same actual integer both affine coordinates')
                need(an==F(1,2**(5+j))*gains[j]/input_gain,'unchanged original gain ratio')
                defects[j]+=w.count('1')-7
                need(an==F(3)**defects[j]/2**(5+j),'actual integer defect')
                need(gains[j]*bank[j]<=yn,'original, unrefreshed completion floor')
                rows.append(dict(block=k+1,halving=j,a=str(an),b=str(bn),word=w,defect=defects[j],
                                 relative_deposit=str(completion/deposits[j]-1),
                                 completion=str(completion),source_value=str(yn),
                                 complete_D=full_depth(yn),
                                 in_cone=bn>=B*an))
                sources[j]=yn;states[j]=(an,bn);deposits[j]=completion
            z=zn
        # Sources are charged at their original depth, never at this clock.
        input_price=F(Z**9,2**(8*depth(Z)))
        paid=[]
        for j,y in bank.items():
            price=F(y**9,2**(8*depth(y)))
            need(price<input_price,'strict complete original payment')
            paid.append(dict(halving=j,z=str(y),depth=depth(y),price_ratio=str(price/input_price)))
        out.append(dict(code=code,original_z=str(Z),native_original_three_divisible=(Z-1)%3==0,
                        original_bank=paid,rows=rows))
    return out


def ge_witness():
    p,q=243,128
    cs=(172,136)
    code='1001101011000100'
    z=1990154519345679494715849384
    z0=z;rows=[];switches=[]
    for k,s in enumerate(code):
        c=cs[int(s)]
        need((p*z+c)%q==0,'prescribed unchanged GE witness')
        z=(p*z+c)//q
        vals=[(115*z+c)&-(115*z+c) for c in cs]
        rows.append(dict(k=k+1,z=str(z),valuations=[v.bit_length()-1 for v in vals]))
        if k+1 < len(code) and code[k+1]!=s:
            before=115*z+cs[int(code[k+1])]
            ternary=before
            order=0
            while ternary%3==0:
                order+=1;ternary//=3
            need(order==2,'primitive ternary order at a genuine GE switch')
            switches.append(dict(k=k+1,next_label=int(code[k+1]),
                                 switched_linear_form=str(before),ternary_order=order))
    need(z==56653619365893201649853102199959,'prescribed complete GE endpoint')
    nexts=[]
    for s,c in enumerate(cs):
        lift=(-(p*z+c)*pow(pow(p,17,q),-1,q))%q
        nexts.append(dict(label=s,lift=lift))
    precision=[]
    for h in range(1,9):
        for s,c in enumerate(cs):
            b=(-(p*z+c)*pow(pow(p,17,q),-1,q))%q
            b2=(-(p*(z+q**h)+c)*pow(pow(p,17,q),-1,q))%q
            need(b==b2,'old truncation counterexample retains same next lift')
            z1=(p*z+c+p**17*b)//q
            z2=(p*(z+q**h)+c+p**17*b2)//q
            need(z2-z1==p*q**(h-1),'complete endpoints lose one digit')
            precision.append(dict(h=h,label=s,difference=str(z2-z1)))
    run_data=[]
    z=z0;i=0
    while i<len(code):
        label=int(code[i]);j=i
        while j<len(code) and code[j]==code[i]:
            j+=1
        length=j-i
        form=115*z+cs[label]
        val=depth(form)
        need(val//7>=length,'run valuation allows exactly this actual run')
        end=z
        for _ in range(length):
            end=(p*end+cs[label])//q
        if j<len(code):
            need(val%7==2 and val//7==length,'infinite-switch necessary remainder')
            raw=form//2**val
            next_form=115*end+cs[1-label]
            next_val=depth(next_form)
            nxt=next_form//2**next_val
            signed_beta=(cs[1-label]-cs[label])//4
            need(p**length*raw+signed_beta==2**(next_val-2)*nxt,
                 'full primitive switch recurrence')
            run_data.append(dict(start=i,length=length,label=label,valuation=val,
                                 raw_odd_cofactor=str(raw),next_valuation=next_val,
                                 next_odd_cofactor=str(nxt),signed_beta=signed_beta,
                                 next_remainder=next_val%7))
        z=end;i=j
    return dict(original_z=str(z0),rows=rows,switches=switches,primitive_runs=run_data,
                nexts=nexts,precision=precision)


def large_depth_family():
    out=[]
    for k in (3,4,8,16,24,32,64):
        a=1 if k%2 else 2
        Z=a*2**(11*k)-16
        M=(Z-752)//256
        L=11*k-10+(a==2)
        need(Z-752==256*M and M==2**(L+2)-3,'unchanged original eighth of paid H')
        need((Z-1)%3==0,'native input three divisible')
        end=literal(Z,U[0]*k)
        need(end==a*P**k-16,'full input word on one fixed ordinary source')
        m2=literal(M,'00')
        need(m2==2**L,'exact Mersenne future, original not repriced')
        need(full_depth(M)==3*L-4,'entire-future depth from the power-of-two maximum')
        price_ratio=F(M**9,2**(8*depth(M)))/F(Z**9,2**(8*depth(Z)))
        need(0<price_ratio<F(1,2**40),'strict original payment')
        relative=F(4*m2,M)-1
        need(relative==F(3,M),'two actual even deposits from the original gain')
        input_D=full_depth(Z)
        floor=F(Z**9,2**(8*depth(Z)))
        x=Z;first_floor_loss=None;first_one=None
        for time in range(25001):
            if first_floor_loss is None and F(x**9,2**(8*depth(x)))<floor:
                first_floor_loss=time
            if x==2:
                first_one=time
                break
            x=3*x//2 if x%2==0 else (x+1)//2
        out.append(dict(k=k,a=a,input_z=str(Z),original_source_z=str(M),Mersenne_clock=2,
                        Mersenne_exponent=L,complete_original_D=3*L-4,
                        original_price_ratio=str(price_ratio),two_step_relative_deposit=str(relative),
                        complete_input_D=input_D,input_is_pd=input_D==3*depth(Z),
                        input_first_floor_loss=first_floor_loss,input_first_native_one=first_one,
                        literal_head_steps=11*k))
    return out


def check_transport():
    out=dict(tail_intersections=tails(),changed_count_tree=tree(),
             same_original_replays=actual_replays(),prescribed_GE=ge_witness(),
             fixed_original_depth_family=large_depth_family())
    need([r for r in out['tail_intersections'] if r['edges']] ==
         [dict(offset=1,edges=[(0,0,0),(0,1,0)],has_infinite_path=True)], 'complete language-overlap table')
    need([(r['counts'][-1]['active'],len(r['entries'])) for r in out['changed_count_tree']] ==
         [(136,40),(136,40),(4084,13),(2046,8),(2046,8)], 'complete finite changed-count tree')
    need(all(not r['returns'] and not r['uniform_unequal_clock_joins'] for r in out['changed_count_tree']),
         'finite returns and forced unequal-clock affine joins')
    rows = [t for r in out['same_original_replays'] for t in r['rows']]
    need(len(rows) == 345 and min(t['complete_D'] for t in rows) == 0 and max(t['complete_D'] for t in rows) == 738,
         'same original replay depth domain')
    ge=out['prescribed_GE']
    need([r['lift'] for r in ge['nexts']] == [5,81], 'prescribed next original-lift digits')
    need(max(ge['rows'][8]['valuations'])//7 == 1 and max(ge['rows'][9]['valuations'])//7 == 3,
         'valuation-rank counterexample on one original')
    family=out['fixed_original_depth_family']
    need([r['complete_original_D'] for r in family] == [65,101,233,497,761,1025,2081], 'exact source-depth witness values')
    need(all(r['complete_input_D'] == 12 and r['input_first_floor_loss'] > r['literal_head_steps'] for r in family),
         'seven actual pd inputs and finite original-price floors')
    need([r['input_first_floor_loss'] for r in family] == [39,49,99,184,278,363,723], 'first input floor losses')
    need([r['input_first_native_one'] for r in family] == [252,264,495,1117,1408,2057,4235], 'finite input convergence')
    return out
