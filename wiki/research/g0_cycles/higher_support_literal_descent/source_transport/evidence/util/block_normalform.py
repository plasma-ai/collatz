"""Exact block transport, Euclidean absorption, and balanced endpoint tests."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import json

from fold_checks import check, phases, primitive, canon, carry, parity, shortcut_phases, exponent_word
from literal import compositions

HERE=Path(__file__).resolve().parent


def flatten(labels,U,V):
    return tuple(bit for s in labels for bit in (U if s else V))


def normalform(w,m=3,b=1,keep=True):
    original=parity(w);A=len(original);K=sum(original);D=2**A-m**K
    C0=carry(original,m);labels=list(original);U=(1,);V=(0,)
    alpha=F(1);beta=F(0);current=original
    max0=max(phases(w,m,b));lastmax=max0
    rows=[];absorptions=0;seen=set()

    def rotate(n):
        nonlocal labels,alpha,beta,current
        prefix=flatten(labels[:n],U,V);q=2**len(prefix);p=m**sum(prefix)
        alpha=alpha*p/q;beta=(p*beta+D*carry(prefix,m))/q
        labels=labels[n:]+labels[:n];current=flatten(labels,U,V)
        check(carry(current,m)==alpha*C0+beta,'root transport through an actual cut')

    while 0 in labels and 1 in labels:
        n=len(labels)
        au,ku,av,kv=len(U),sum(U),len(V),sum(V)
        du,dv=2**au-m**ku,2**av-m**kv
        cu,cv=carry(U,m),carry(V,m)
        cross=dv*cu-du*cv
        check(cross>0 and gcd(cross,abs(D))==1,'Euclidean cross determinant is a full-modulus unit')
        P=Q=0;prefix=0;later=sum(sum(U if lab else V) for lab in labels)
        for lab in labels:
            block=U if lab else V;later-=sum(block)
            weight=2**prefix*m**later
            if lab:P+=weight
            else:Q+=weight
            prefix+=len(block)
        check(D==du*P+dv*Q and carry(current,m)==cu*P+cv*Q,
              'both source return coefficients split over the same actual block arrangement')
        if (b*carry(current,m))%abs(D)==0:
            check((b*P)%abs(D)==0 and (b*Q)%abs(D)==0,'integer source forces both block totals')
            pp,qq=F(b*P,D),F(b*Q,D)
            check(b==du*pp+dv*qq,'unit forcing in the positive integer block cone')
            if b==1 and D>0:check(not(du>0 and dv>0),'two contracting Euclidean blocks exclude unit forcing')
        uu=any(labels[j]==labels[(j+1)%n]==1 for j in range(n))
        vv=any(labels[j]==labels[(j+1)%n]==0 for j in range(n))
        if uu and vv:
            # Keep the return cut outside every swapped UV pair.
            if labels[-1]==1 and labels[0]==0:rotate(1)
            old=current;ss=[j for j in range(n-1) if labels[j:j+2]==[1,0]]
            for j in ss:labels[j],labels[j+1]=0,1
            current=flatten(labels,U,V);beta+=carry(current,m)-carry(old,m)
            check(carry(current,m)==alpha*C0+beta,'complete correlated root identity')
            target=exponent_word(current);xs=phases(target,m,b)
            check(sum(target)==A and len(target)==K,'original counts retained')
            shortcut_phases(current,m,b)
            lower=max(xs)<lastmax
            if m==3 and b>0 and D>0:check(lower,'block transport strictly reduces maximum')
            key=canon(current)
            check(key not in seen,'strict transport cannot revisit a word')
            seen.add(key)
            row=dict(word=target,U=U,V=V,labels=labels.copy(),alpha=str(alpha),beta=str(beta),
                     full_zero=beta.numerator%abs(D)==0,Q=xs[0].denominator,
                     admitted=xs[0].denominator==1,max=str(max(xs)),lower_from_source=max(xs)<max0)
            if keep:rows.append(row)
            else:rows.append({k:row[k] for k in ('full_zero','admitted','lower_from_source')})
            lastmax=max(xs)
        else:
            # A stable label word has isolated U's or isolated V's.
            rotate(labels.index(1));old=current;new=[];j=0
            if not uu:
                while j<len(labels):
                    if labels[j]:
                        check(j+1<len(labels) and labels[j+1]==0,'isolated U pairs with V')
                        new.append(1);j+=2
                    else:new.append(0);j+=1
                U=U+V
                check((2**len(V)-m**sum(V))*carry(U,m)-(2**len(U)-m**sum(U))*carry(V,m)==m**kv*cross,
                      'first Euclidean cross determinant update')
            else:
                check(not vv,'isolated V branch')
                while j<len(labels):
                    check(labels[j]==1,'each V has preceding U')
                    if j+1<len(labels) and labels[j+1]==0:new.append(0);j+=2
                    else:new.append(1);j+=1
                V=U+V
                check((2**len(V)-m**sum(V))*carry(U,m)-(2**len(U)-m**sum(U))*carry(V,m)==2**au*cross,
                      'second Euclidean cross determinant update')
            check(len(new)<len(labels),'Euclidean absorption reduces block count')
            labels=new;current=flatten(labels,U,V)
            check(current==old,'absorption changes only block notation')
            absorptions+=1
    terminal=exponent_word(current);end=primitive(terminal)
    d=gcd(A,K)
    check(len(end)==K//d,'primitive endpoint has coprime totals')
    balanced=tuple(((j+1)*A)//K-(j*A)//K for j in range(K))
    check(canon(terminal)==canon(balanced),'Euclidean endpoint equals mechanical word')
    return dict(w=w,m=m,b=b,D=D,source_max=str(max0),steps=rows,absorptions=absorptions,
                terminal=terminal,primitive_terminal=end,terminal_Q=phases(end,m,b)[0].denominator)


def main():
    counts=dict(words=0,proper_native_sources=0,steps=0,full_zero_steps=0,
                integral_first_failure_later_repair=0,any_lower_native=0,
                primitive_balanced_gcd_failure=0)
    witnesses={};finals={}
    for K in range(2,11):
        for A in range(K,2*K):
            if gcd(A,K)!=1 or 2**A<=3**K:continue
            for w in compositions(A,K):
                if canon(w)!=w:continue
                counts['words']+=1;D=2**A-3**K;C=carry(parity(w));b=D//gcd(D,C)
                counts['proper_native_sources']+=b<D
                r=normalform(w,3,b,keep=False);steps=r['steps'];counts['steps']+=len(steps)
                counts['full_zero_steps']+=sum(s['full_zero'] for s in steps)
                counts['any_lower_native']+=any(s['admitted'] and s['lower_from_source'] for s in steps)
                if steps and not steps[0]['admitted'] and any(s['admitted'] for s in steps[1:]):
                    counts['integral_first_failure_later_repair']+=1
                    if 'native_repair' not in witnesses:witnesses['native_repair']=normalform(w,3,b)
                if any(s['full_zero'] for s in steps) and 'full_zero' not in witnesses:
                    witnesses['full_zero']=normalform(w,3,b)
    balanced_bad=[];balanced_cells=0
    for K in range(2,101):
        for A in range(K,2*K):
            if gcd(A,K)!=1 or 2**A<=3**K:continue
            balanced_cells+=1
            w=tuple(((j+1)*A)//K-(j*A)//K for j in range(K))
            D=2**A-3**K;C=carry(parity(w));g=gcd(D,C)
            if g>1:
                counts['primitive_balanced_gcd_failure']+=1
                if len(balanced_bad)<8:balanced_bad.append(dict(w=w,K=K,A=A,D=D,C=C,gcd=g,Q=D//g))
    specs=[('retained',(1,)*12+(2,3,7),3,1),
           ('coprime7',(1,1,1,1,1,6,2),3,1),
           ('coprime17',(1,)*13+(14,1,2,2),3,1),
           ('eight',(1,1,3,1,1,2,1,3),3,233),
           ('minus5',(1,2),3,-1),('minus17',(1,1,1,2,1,1,4),3,-1),
           ('five13',(1,1,5),5,1),('five17',(1,3,3),5,1),('fiveleast',(1,4),5,1),
           ('negative5',(1,2),3,1),('negative17',(1,1,1,2,1,1,4),3,1),
           ('offset59raw',(1,1,1,3,1,3),3,59),
           ('offset59least',(1,2,1,2,1,3),3,59),
           ('offset59eleven',(1,3,2,1,1,2,5,1,1,4,7),3,59)]
    controls=[dict(name=name,**normalform(w,m,b)) for name,w,m,b in specs]
    out=dict(counts=counts,witnesses=witnesses,balanced_cells=balanced_cells,
             balanced_bad=balanced_bad,controls=controls)
    return out
