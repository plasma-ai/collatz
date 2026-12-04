"""Exact paired-word phase transfer and its relevant near resonances.

Polynomial identities are compared as integer coefficient dictionaries. The
spectral lower certificate uses rational inequalities, not floating FFT output.
All literal packet counts keep their common real interval and terminal guard.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import json

from straightening_check import HERE, state, core_bounds, kb, replay, need


def word_packet(prefix,pairs,tail):
    base=list(prefix)
    swaps=[]
    for pair in pairs:
        if pair=="M":
            swaps.append(len(base));base.extend((2,3))
        else:base.extend(pair)
    base.extend(tail)
    return tuple(base),swaps


def packet_data(base,swaps,q=3,sign=1):
    j,k,c=state(base,q);m=2**(j+4);inv=pow(q**k,-1,m)
    increments=[]
    for i in swaps:
        jp,kp,_=state(base[:i],q)
        js,ks,_=state(base[i+2:],q)
        gamma=4*q*q*(q-2)*2**js*q**kp
        changed=base[:i]+(3,2)+base[i+2:]
        jj,kk,cc=state(changed,q)
        need((jj,kk)==(j,k) and cc-c==gamma,"full guarded commutator deposit")
        increments.append((-sign*gamma*inv)%m)
    phases={r:((2**j*r-sign*c)*inv)%m for r in (4,8,12)}
    return j,k,c,m,phases,increments


def polynomial_test(prefix,t,q,sign):
    base,swaps=word_packet(prefix,["M"]*t,(2,))
    j,k,c,m,phases,delta=packet_data(base,swaps,q,sign)
    # Both products retain the first next-depth sign and current-row sign.
    poly=Counter({phases[8]:1,phases[12]:-1})
    for i,d in enumerate(delta):
        new=Counter(poly)
        for a,v in poly.items():new[(a+d)%m]+=(-1 if i==0 else 1)*v
        poly=Counter({a:v for a,v in new.items() if v})
    direct=Counter()
    unsigned=set()
    for choices in product((0,1),repeat=t):
        word=list(base)
        for bit,i in zip(choices,swaps):
            if bit:word[i:i+2]=[3,2]
        jj,kk,cc=state(word,q)
        need((jj,kk)==(j,k),"packet fixed type")
        for r,rsign in ((8,1),(12,-1)):
            phase=((2**j*r-sign*cc)*pow(q**k,-1,m))%m
            need(phase==(phases[r]+sum(bit*d for bit,d in zip(choices,delta)))%m,"all swaps add before reduction")
            need(phase not in unsigned,"ordinary phase injectivity before interval restriction")
            unsigned.add(phase)
            direct[phase]+=rsign*(-1 if choices[0] else 1)
    need(poly==direct,"exact signed group-algebra factorization")
    return dict(prefix=prefix,swaps=t,q=q,sign=sign,terms=len(poly))


def near_resonance(prefix,t,q=3,sign=1,spacing=0):
    # Put fixed all-two pieces after each exchange. The terminal last letter
    # stays frozen, so every orientation has the same terminal guard.
    base=list(prefix);swaps=[]
    for i in range(t):
        swaps.append(len(base));base.extend((2,3));base.extend((2,)*spacing)
    base.append(2);base=tuple(base)
    j,k,c,m,phases,delta=packet_data(base,swaps,q,sign)
    frequency=0;previous_den=1;errors=[];denominators=[]
    for i,d in enumerate(delta):
        v=(d&-d).bit_length()-1
        den=m//2**v;unit=(d//2**v)%den
        need(unit%2==1 and den>previous_den,"increasing dyadic character precision")
        if i==0:
            # An odd numerator near 1/4 makes the signed first factor large.
            numerator=den//4+1
        else:
            numerator=unit*frequency%previous_den
            if numerator>previous_den//2:numerator-=previous_den
            need(abs(Q(numerator,den))<=Q(1,256),"each later cosine is near a resonance")
        new_frequency=(numerator*pow(unit,-1,den))%den
        need(i==0 or new_frequency%previous_den==frequency,"bit lift preserves earlier phases")
        frequency=new_frequency;previous_den=den
        errors.append(Q(numerator,den));denominators.append(den)
    need(frequency%2==1,"current-row contrast is not annihilated")
    for d,e in zip(delta,errors):need(Q(frequency*d%m,m)%1==e%1,"all simultaneous character phases exact")
    # |1-exp(2 pi i rowshift)|=sqrt(2)>1 for odd frequency. Also
    # |sin pi x|>=2 dist(x,Z), cos(pi x)>=1-5x^2 at these phases.
    lower=2*abs(errors[0])*(1-5*sum(e*e for e in errors[1:]))
    need(lower>0,"positive rational Fourier lower certificate")
    return dict(prefix=prefix,swaps=t,q=q,sign=sign,spacing=spacing,
                modulus=m,frequency=frequency,phase_errors=errors,
                normalized_mixed_lower=lower,normalized_mixed_lower_float=float(lower),
                square_root_decay_fails=lower*lower>Q(1,2**t))


def packet_key(prefix,word):
    tail=word[len(prefix):]
    frozen=1 if len(tail)%2 else 2
    if len(tail)<frozen:return ((),tail)
    pairs=[]
    for i in range(0,len(tail)-frozen,2):
        pair=tail[i:i+2]
        pairs.append("M" if pair[0]!=pair[1] else pair)
    return tuple(pairs),tail[len(tail)-frozen:]


def actual_packet_test():
    b=60;prefix=(2,3,3);target=kb(b)
    profiles=json.loads((HERE/"type_60.json").read_text())
    expected={p:tuple(w) for p,w in profiles["histories"] if tuple(w[:len(prefix)])==prefix}
    packets=defaultdict(list)
    def walk(word,k):
        if k>=target:
            packets[packet_key(prefix,word)].append(word);return
        for d in (2,3):walk(word+(d,),k+d)
    walk(prefix,sum(prefix))
    recovered={};classes=Counter();within=Q(0);root=Counter();mixed_signs=Counter();witnesses={}
    @lru_cache(None)
    def constants(n2,n3):
        j,k,_=state((2,)*n2+(3,)*n3)
        return j,k,2**(j+4),pow(3**k,-1,2**(j+4)),core_bounds(2**b,2**(b+1),n2,n3)
    for key,words in packets.items():
        pairs,tail=key;base,swaps=word_packet(prefix,pairs,tail)
        need(len(words)==2**len(swaps),"complete independent formal packet")
        j,k,c,m,phases,delta=packet_data(base,swaps)
        jj,kk,mm,inv,(lo,hi)=constants(base.count(2),base.count(3))
        need((j,k,m)==(jj,kk,mm),"shared full type interval")
        cells=Counter();values=[]
        for choices in product((0,1),repeat=len(swaps)):
            word=list(base)
            for bit,i in zip(choices,swaps):
                if bit:word[i:i+2]=[3,2]
            word=tuple(word);_,_,cw=state(word)
            shift=sum(bit*d for bit,d in zip(choices,delta))
            for r in (4,8,12):
                y=(phases[r]+shift)%m
                if not max(4,lo)<=y<=hi or (tail[-1]==2 and y%3==0):continue
                p=(3**k*y+cw)//2**j
                need(replay(p,target)==(word,y),"actual packet full replay")
                need(p not in recovered,"one literal integer per canonical packet")
                recovered[p]=word;cells[r,word[len(prefix)]]+=1
                values.append([p,y,r,word[len(prefix)],word])
        for a,v in cells.items():root[a]+=v
        t=sum(cells[r,d] for r in (8,12) for d in (2,3))
        det=cells[8,2]*cells[12,3]-cells[8,3]*cells[12,2]
        if t:within+=Q(det,t)
        classes[(len(swaps),t)]+=1
        z=cells[8,2]-cells[8,3]-cells[12,2]+cells[12,3]
        if t:
            mixed_signs[(z>0)-(z<0)]+=1
            if z and ((z>0)-(z<0)) not in witnesses:
                witnesses[(z>0)-(z<0)]=dict(pairs=pairs,tail=tail,words=len(words),
                    full_type=[base.count(2),base.count(3)],interval=[lo,hi],modulus=m,
                    weights=[[cells[r,d] for d in (2,3)] for r in (4,8,12)],literal_values=values)
    need(recovered==expected,"packet transfer reconstructs every complete actual prefix integer")
    t=sum(root[r,d] for r in (8,12) for d in (2,3))
    det=root[8,2]*root[12,3]-root[8,3]*root[12,2]
    total=Q(det,t)
    return dict(b=b,prefix=prefix,formal_words=sum(map(len,packets.values())),packets=len(packets),
                actual=len(recovered),weights=[[root[r,d] for d in (2,3)] for r in (4,8,12)],
                packet_classes=[[a,b,n] for (a,b),n in sorted(classes.items())],
                actual_nonempty_packets=sum(n for (sw,t),n in classes.items() if t),
                relevant_singleton_packets=sum(n for (sw,t),n in classes.items() if t==1),
                within_packet_covariance=within,total_covariance=total,between_packet_covariance=total-within,
                mixed_signs=dict(mixed_signs),witnesses=witnesses)


def main():
    identities=[polynomial_test(prefix,t,q,sign) for prefix in ((),(2,3,3))
                for t in (1,2,4,8) for q,sign in ((3,1),(3,-1),(5,1))]
    resonances=[near_resonance((2,3,3),t,q,sign) for t in (1,2,4,8,16,32,64)
                for q,sign in ((3,1),(3,-1),(5,1))]
    sparse=near_resonance((2,3,3),16,spacing=4)
    actual=actual_packet_test()
    out=dict(identities=identities,resonances=resonances,sparse_resonance=sparse,
             actual_packet_test=actual,
             standing="Exact phase transfer and a frequencywise counterexample, not a selected-count refutation.")
    (HERE/"packet_transfer_result.json").write_text(json.dumps(out,indent=2,default=str)+"\n")
    print(json.dumps(dict(identities=len(identities),actual_prefix=actual["prefix"],formal_words=actual["formal_words"],
                         packets=actual["packets"],ordinary_pasts=actual["actual"],weights=actual["weights"],
                         nonempty_packets=actual["actual_nonempty_packets"],singletons=actual["relevant_singleton_packets"],
                         within=actual["within_packet_covariance"],between=actual["between_packet_covariance"],
                         total=actual["total_covariance"],mixed_signs=actual["mixed_signs"]),default=str))
    for row in resonances:
        if row["q"]==3 and row["sign"]==1:
            print(json.dumps({k:row[k] for k in ("swaps","normalized_mixed_lower_float","square_root_decay_fails")}))


if __name__=="__main__":main()
