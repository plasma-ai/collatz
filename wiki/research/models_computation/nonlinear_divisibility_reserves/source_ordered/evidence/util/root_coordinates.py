"""Literal incoming-odd-chain coordinates for the even-unit interface.

This is an exact reparametrization, not a proof of global payment. The
quadratic trial below deliberately fails. Tests keep one actual source,
its ancestor, its even endpoint and its actual quotient together.
"""
from __future__ import annotations

import json
from pathlib import Path

from .attack_checks import require, step

HERE=Path(__file__).resolve().parent


def v(n,p):
    require(n>0,'positive valuation argument')
    k=0
    while n%p==0:
        n//=p
        k+=1
    return k


def root(n):
    require(n>0 and n%3,'native positive ternary unit')
    if n==1:
        return 1,0
    p=v(n+1,3)
    a=2**p*((n+1)//3**p)-1
    if a==1 or a%3==0:
        require(p>0,'valid root correction')
        p-=1
        a=2**p*((n+1)//3**p)-1
    require(a>1 and a%3,'ordinary unit root')
    require(a%3==1 or a%9==5 or a==2,'root domain')
    return a,p


def odd_clock(n):
    return v(n+1,2) if n>1 else 0


def even_endpoint(n):
    j=odd_clock(n)
    return 3**j*((n+1)//2**j)-1 if n>1 else 1


def root_edge(r):
    require(root(r)==(r,0) and r>1,'root-edge source')
    e=even_endpoint(r)
    y=e//2
    s,depth=root(y)
    return s,1+odd_clock(y),e,y,depth


def check_source(n):
    r,p=root(n)
    x=r
    for _ in range(p):
        require(x>1 and x%2,'actual incoming odd guard')
        x=step(x)
    require(x==n and root(r)==(r,0),'literal root history')
    require(odd_clock(r)==p+odd_clock(n),'source and image clock compatibility')
    require(even_endpoint(r)==even_endpoint(n),'one shared terminal even state')
    if n>1:
        if n%2:
            require(root(step(n))[0]==r,'odd edge keeps root')
            require(odd_clock(step(n))+1==odd_clock(n),'odd edge clock pays')
        else:
            s,c,e,y,depth=root_edge(r)
            require(e==n and y==n//2 and s==root(y)[0],'exact even-unit conjugacy')
            x=y
            for _ in range(c-1):
                require(x>1 and x%2,'outgoing odd guard')
                x=step(x)
            require(x==even_endpoint(s),'compressed actual target')


def control_even_cycles():
    rows=[]
    for mult,offset,start in ((3,-1,5),(3,-1,17),(5,1,13),(5,1,17)):
        xs=[start]
        x=step(start,mult,offset)
        while x!=start:
            require(x>1 and x not in xs and len(xs)<100,'literal control cycle')
            xs.append(x)
            x=step(x,mult,offset)
        evens=[x for x in xs if x%2==0]
        weight=0
        edges=[]
        for e in evens:
            y=e//2
            count=1
            while y%2:
                require(y>1 and count<=len(xs),'halted control odd run')
                y=step(y,mult,offset)
                count+=1
            require(y in evens,'compressed cycle endpoint')
            edges.append([e,y,count])
            weight+=count
        require(weight==len(xs)>0,'positive total cost cannot be paid around cycle')
        rows.append({'map':[mult,offset],'start':start,'edges':edges,'total_weight':weight})
    return rows


def adaptive_merger_test(n):
    """One conditional induction step, not an unrecorded halt oracle."""
    bound=2*n.bit_length()**2+(9 if n==27 else 0)
    x=n
    first=None
    glide=None
    word=''
    for j in range(bound+1):
        a,p=root(x)
        if a<n and first is None:
            first={'j':j,'head_odd_count':p,'smaller_unit':a,'endpoint':x,
                   'forward_word':word}
        if x<n:
            glide=j
            break
        word+=str(x%2)
        x=step(x)
    return {'n':n,'height':n.bit_length(),'window':bound,
            'first_merger':first,'glide_within_window':glide}


def adversarial_crt_tests():
    rows=[]
    for J,D in ((7,5),(15,11),(31,23),(63,47),(127,95),(255,191)):
        binary=2**(J+1)
        ternary=3**D
        t=((2**J-2)*pow(ternary,-1,binary))%binary
        while t%3==0:
            t+=binary
        n=1+ternary*t
        require(v(n+1,2)==J and v(n-1,3)==D,'exact joint CRT source')
        row=adaptive_merger_test(n)
        require(row['first_merger'] is not None,'adaptive joint first test')
        require(row['first_merger']['j']>J,'all initial odd-prefix mergers obstructed')
        row.update({'initial_odd_run':J,'incoming_ternary_depth':D})
        rows.append(row)
    return rows


def certify_adaptive_inputs(rows):
    from .source_certificates import sparse_descent_certificate, replay_sparse_by_source
    scores,origins,certs={1:0},{1:1},[]
    sparse_descent_certificate(27,scores,certs,origins)
    for row in rows:
        n=row['n']
        a=row['first_merger']['smaller_unit']
        sparse_descent_certificate(a,scores,certs,origins)
        require(origins[a]<=a<n,'earlier original anchor')
        sparse_descent_certificate(n,scores,certs,origins)
    replay=replay_sparse_by_source(certs)
    require(all(row['n'] in replay for row in rows),'targeted sparse source cover')
    require(all(row['first_merger']['smaller_unit'] in replay for row in rows),
            'targeted earlier-unit certificates')
    return {'source_certificates':len(certs),'stored_vertices':len(replay),
            'declared_sources':len(rows)}


def run():
    data=json.loads((HERE.parent/'assets/inputs.json').read_text())
    # The retained input file is a declared finite list, not a new census.
    native=data if isinstance(data,list) else data['sources']
    inputs={1,2,5,7,13,14,20,26,31,82,187,190,211,422,476,487}
    inputs.update(n for n in native if n%3)
    for n in inputs:
        check_source(n)
        if n>1:
            check_source(step(n))
    r7=root_edge(7)
    r14=root_edge(14)
    require(r7[:2]==(13,2) and r14[:2]==(7,4),'retained native trial failures')
    f=lambda r:r.bit_length()**2 if r>1 else 0
    require(f(7)-f(13)-2==-9,'quadratic root trial fails')
    require(root_edge(187)[:2]==(211,3),'native equal-feature root edge')
    require((187).bit_length()==(211).bit_length()==8
            and odd_clock(187)==odd_clock(211)==2,'equal root readout features')
    adversarial=adversarial_crt_tests()
    rows={'declared_inputs':len(inputs),'quadratic_trial':{
        'root_edge':[7,13],'even_edge':[26,20],'weight':2,'margin':-9},
        'two_edge_chain':[[14,7,4],[7,13,2]],'controls':control_even_cycles(),
        'equal_feature_edge':{'roots':[187,211],'features':[8,2],
                              'even_sources':[422,476],'weight':3},
        'adaptive_adversarial_tests':adversarial,
        'targeted_sparse_replay':certify_adaptive_inputs(adversarial),
        'old_exception':adaptive_merger_test(31)}
    return rows
