"""Recheck paired shared values and the exact signed forcing at every phase."""
import sys
from fractions import Fraction as Q
from math import gcd
import json
from common import capped_words,word_data,cycle_values,rotate_capped
from folded_shared_values import fold,primitive


def pair(w,c=1):
    K,E,ps,D,C=word_data(w)
    if gcd(K,E)!=2:return None
    fr=fold(w,3,c)
    if 'A' not in fr or fr['A']==1:return None
    A=fr['A'];power=A-1
    if power&(power-1):raise RuntimeError('two-power classification')
    t=power.bit_length()-1;k,e=K//2,E//2;B=power-1;xs=cycle_values(w,3,c)
    low=[];delta=[];separation=[]
    for j in range(k):
        inds=[j,j+k]
        inds.sort(key=lambda i:(i*e-k*ps[i])//k)
        a,b=inds
        gap=(b*e-k*ps[b])//k-(a*e-k*ps[a])//k
        if gap!=t:raise RuntimeError('unequal separation')
        low.append(a);delta.append(power*xs[a]-xs[b]);separation.append(gap)
    signs=[]
    for j in range(k):
        swapped=(low[j]+1)%K!=low[(j+1)%k]
        sign=-1 if swapped else 1;b=fr['fold_word'][j];signs.append(sign)
        if swapped and b<t+1:raise RuntimeError('swap exponent')
        if 3*delta[j]+c*B!=sign*2**b*delta[(j+1)%k]:
            raise RuntimeError('signed row')
    if signs.count(-1)%2!=1:raise RuntimeError('connected cover parity')
    return dict(word=w,c=c,t=t,A=A,B=B,fold_word=fr['fold_word'],
                signs=signs,delta=list(map(str,delta)),minimum=str(min(xs)))


if __name__=='__main__':
    count=0;fixtures=[]
    for K,E in [(6,10),(10,16)]:
        for w in capped_words(K,E):
            if not primitive(w):continue
            row=pair(w)
            if row:
                count+=1
                if len(fixtures)<3:fixtures.append(row)
    print(json.dumps(dict(pair_identities=count,fixtures=fixtures)),flush=True)
    print(json.dumps(dict(offset_59_pair_control=pair((1,1,1,1,1,5),59))),flush=True)
    for w in capped_words(15,24):
        if not primitive(w):continue
        fr=fold(w)
        if fr.get('A')==1 and min(cycle_values(w))>=5:
            print(json.dumps(dict(pure_two_primitive=dict(word=w,fold=fr))),flush=True)
            break
