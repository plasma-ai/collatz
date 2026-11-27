"""Finite real pruning and two-sided integer pinning; no infinite inference."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json
import math

from common import ROOT, need


def future_residue(word, p, q):
    a, dep = 1, 0
    for i, s in enumerate(word):
        dep = p*dep+(p-q)*s*q**i
        a *= p
    mod = q**len(word)
    return (-dep*pow(a,-1,mod)) % mod


def follow(h, word, p, q):
    hs = [h]
    for s in word:
        num = p*h+(p-q)*s
        need(num % q == 0, 'literal integer path')
        h = num//q
        need(h > 0, 'positive same integer path')
        hs.append(h)
    return hs


def real_words(delta, N, p=9, q=8):
    states = [((),F(0),F(1))]
    counts = [1]
    for n in range(N):
        new = []
        for tail, lo, hi in states:
            for s in (0,1):
                low = max(lo, 1-p*delta) if s else lo
                high = hi if s else min(hi,p*delta)
                if low <= high:
                    new.append(((s,)+tail, ((p-q)*s+q*low)/p,
                                ((p-q)*s+q*high)/p))
        states = new
        counts.append(len(states))
    # Every retained real word has a positive ordinary integer realizer,
    # with that same sequence and the allowed real error at every cut.
    for word,lo,hi in states:
        h = future_residue(word,p,q)
        if h == 0:
            h = q**N
        hs = follow(h,word,p,q)
        phi = (lo+hi)/2
        theta = (h+phi)/q
        for i,s in enumerate(word):
            k = (hs[i]+s)//q
            need((hs[i]+s) % q == 0, 'full binary guard')
            need(abs(theta-k) <= delta, 'real admissibility jointly realized')
            theta *= F(p,q)
    return dict(delta=str(delta), counts=counts,
                every_retained_word_has_integer_realizer=True)


def two_sided(j,p,q,coset=None):
    R=p-q
    modp,modq=p**j,q**j
    scale=modp*modq
    past=[]
    future=[]
    for word in product((0,1),repeat=j):
        dep=0
        for i,s in enumerate(word):
            dep=p*dep+R*s*q**i
        a=(dep*pow(modq,-1,modp)) % modp
        b=(-dep*pow(modp,-1,modq)) % modq
        past.append((word,a))
        future.append((word,b))
    values=set()
    examples=[]
    max_initial=0
    for left,a in past:
        for right,b in future:
            mid=a+modp*((b-a)*pow(modp,-1,modq) % modq)
            if coset is not None:
                mid += scale*((coset-mid)*pow(scale,-1,R) % R)
            if mid==0:
                mid=scale*(R if coset is not None else 1)
            start=mid
            for s in reversed(left):
                num=q*start-R*s
                need(num % p==0, 'complete past congruence')
                start=num//p
                need(start>0, 'positive past')
            hs=follow(start,left+right,p,q)
            need(hs[j]==mid,'same central integer')
            need(0<mid<=scale*(R if coset is not None else 1),'small central representative')
            if coset is not None:
                need(all(v % R==coset for v in hs),'whole preserved coset')
            values.add(mid)
            max_initial=max(max_initial,start)
            if len(examples)<3 and 0<sum(left+right)<2*j:
                examples.append(dict(word=''.join(map(str,left+right)),start=start,center=mid))
    need(len(values)==4**j,'all two-sided words remain distinct and realizable')
    return dict(p=p,q=q,j=j,coset=coset,words=4**j,distinct_positive_centers=len(values),
                scale=scale, min_center=min(values),max_center=max(values),
                max_initial=max_initial, examples=examples)


def lifts(N):
    classes=[0]
    mod=1
    for n in range(N):
        next_classes=[]
        for c in classes:
            # Append each next digit by the exact congruence, not by tracing
            # every one of the eight trial lifts.
            h=c
            for _ in range(n):
                h=(9*h+7)//8
            for s in (0,1):
                t=(-(9*h+s)*pow(9**(n+1),-1,8)) % 8
                new=c+t*mod
                hs=new
                for _ in range(n):
                    hs=(9*hs+7)//8
                need((9*hs+s)%8==0,'zero-lift next congruence')
                next_classes.append(new)
        classes=next_classes
        mod *= 8
    return classes


def prediction_test():
    # This is a census of different ordinary originals, not one orbit.
    samples=[]
    for origin in lifts(13):
        if origin == 0:
            continue
        h=origin
        word=[]
        hs=[h]
        while h%8 in (0,7):
            s=int(h%8==7)
            word.append(s)
            h=(9*h+s)//8
            hs.append(h)
            need(len(word)<1000,'finite survivor cap')
        samples.append((origin,word,hs))
    rows=[]
    for j in range(1,11):
        contexts={}
        for origin,word,hs in samples:
            for n in range(j,len(word)-2):
                key=tuple(word[n-j:n])
                nxt=tuple(word[n:n+3])
                contexts.setdefault(key,{}).setdefault(nxt,(origin,n,hs[n]))
        ambiguous=[(k,v) for k,v in contexts.items() if len(v)>1]
        example=None
        if ambiguous:
            key,following=ambiguous[0]
            example=dict(past=''.join(map(str,key)), nexts=[dict(bits=''.join(map(str,b)),origin=v[0],clock=v[1],height=v[2]) for b,v in list(following.items())[:2]])
        rows.append(dict(past_length=j,seen_contexts=len(contexts),ambiguous_contexts=len(ambiguous),example=example))
    # For a fixed bounded integer, p^j larger than the height determines
    # the height from its past residue. Compare exact heights at that cutoff.
    pinned={}
    comparisons=0
    for origin,word,hs in samples:
        for n in range(1,len(word)-2):
            j=1
            while 9**j<=hs[n]:
                j+=1
            if j>n:
                continue
            key=(j,tuple(word[n-j:n]))
            old=pinned.setdefault(key,(hs[n],tuple(word[n:n+3])))
            need(old==(hs[n],tuple(word[n:n+3])),'height-qualified past pinning')
            comparisons+=1
    return dict(originals=len(samples),max_survival=max(len(w) for _,w,_ in samples),
                past_context_tests=rows,height_qualified_comparisons=comparisons,
                scope='Finite predictor ambiguity across different integer origins; no infinite counterexample.')


def same_original_prediction():
    fixture=json.loads((ROOT/'wiki/research/g2_original_source_carry/run_clearing/evidence/assets/original_bank.json').read_text())
    h=(int(fixture['input_z'])+4)//2
    origin=h
    word=[]
    hs=[]
    while h%8 in (0,7):
        hs.append(h)
        s=int(h%8==7)
        word.append(s)
        h=(9*h+s)//8
        need(len(word)<1000,'unchanged original finite cap')
    rows=[]
    first_unambiguous=None
    for j in range(1,len(word)-2):
        seen={}
        for n in range(j,len(word)-2):
            seen.setdefault(tuple(word[n-j:n]),{}).setdefault(tuple(word[n:n+3]),n)
        amb=[(key,val) for key,val in seen.items() if len(val)>1]
        if not amb and first_unambiguous is None:
            first_unambiguous=j
        if j in (1,2,4,8,12,16,20,24,32,40,64,128) or j==first_unambiguous:
            example=None
            if amb:
                key,val=amb[0]
                example=dict(past=''.join(map(str,key)),nexts=[dict(bits=''.join(map(str,k)),clock=v,height=str(hs[v])) for k,v in list(val.items())[:2]])
            rows.append(dict(j=j,contexts=len(seen),ambiguous=len(amb),example=example))
    # Exact p-adic height cut: this many past digits pins h from its
    # residue once the ordinary upper height bound is actually supplied.
    height_cuts=[]
    for n in (0,64,128,192,len(hs)-1):
        j=0
        while 9**j<=hs[n]:
            j+=1
        height_cuts.append(dict(clock=n,required_past=j,available_past=n))
    both=[]
    for n in range(len(word)):
        j=1
        while 72**j<=hs[n]:
            j+=1
        if j>n or n+j>len(word):
            continue
        dep=0
        for i,s in enumerate(word[n-j:n]):
            dep=9*dep+s*8**i
        a=dep*pow(8**j,-1,9**j) % 9**j
        b=future_residue(word[n:n+j],9,8)
        center=a+9**j*((b-a)*pow(9**j,-1,8**j) % 8**j)
        need(center==hs[n],'ordinary size-qualified two-sided pinning')
        both.append(dict(clock=n,past_and_future=j,center_bits=center.bit_length(),exact_match=True))
    return dict(h0=str(origin),length=len(word),exit_h=str(h),exit_residue=h%8,
                first_empirically_unambiguous_past=first_unambiguous,
                past_tests=rows,height_cuts=height_cuts,two_sided_height_pins=both,
                scope='One unchanged ordinary source, finite observed prediction only; it exits at the recorded clock.')


def check_rational():
    real=[real_words(d,14) for d in (F(1,16),F(1,15),F(1,12),F(1,10),F(1,9))]
    crt=[two_sided(7,9,8),two_sided(5,243,128,106),two_sided(5,2187,2048,0)]
    prediction=prediction_test()
    same=same_original_prediction()
    out=dict(real_pruning=real,two_sided=crt,prediction=prediction,same_original_prediction=same)
    need([r['counts'][-1] for r in real] == [508,4142,16230,16384,16384],
         'finite real overlap counts')
    need(prediction['originals'] == 8191 and prediction['height_qualified_comparisons'] == 281,
         'positive finite predictor domain')
    need(all(r['ambiguous_contexts'] == 2**r['past_length'] for r in prediction['past_context_tests']),
         'all finite predictor contexts remain ambiguous')
    need(same['length'] == 247 and same['first_empirically_unambiguous_past'] == 18,
         'same retained original prediction scope')
    need([(r['clock'],r['past_and_future']) for r in same['two_sided_height_pins']] == [(123,123),(124,123)],
         'ordinary two-sided height pinning cuts')
    return out
