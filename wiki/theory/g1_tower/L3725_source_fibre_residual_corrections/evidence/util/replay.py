"""Exact witness replay; no optimizer, sampled norm, or private input."""
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import sys

COMMON=Path(__file__).resolve().parents[3]/'L3724_residual_block_moments/evidence/util'
sys.path.insert(0,str(COMMON))
import residual_model as c
from residual_model import checker,require
from timed_paths import generators,paths


def evaluate_key(key,n):
    return next(iter(c.evaluate({key:1},n)))


def images(pair,keys):
    out=[];last=0
    for arm,P in enumerate(pair):
        rows=defaultdict(list)
        for j,(t,g) in enumerate(keys):
            for (u,q),v in P.items():
                rows[t+u,c.mulg(g,q)].append((j,v))
                last=max(last,t+u)
        out.extend((arm,row) for row in rows.values())
    return out,last


def certificate(rows,keys,values,denominator):
    require(len(keys)==len(values) and values[0]==denominator,'normalized complete coefficient vector')
    require(keys[0]==(0,c.ONE) and all(t>0 for t,_ in keys[1:]),'entire time-zero row one')
    sums=[0,0];gradient=[0]*len(values)
    for arm,row in rows:
        value=sum(v*values[j] for j,v in row)
        sums[arm]+=value*value
        for j,v in row:gradient[j]+=v*value
    norms=[F(s,denominator**2) for s in sums]
    L=max(t for t,_ in keys)
    constant=(L+1)*(L+2)//2
    error=F(constant**2*sum(v*v for v in gradient[1:]),denominator**2)
    return dict(energy=sum(norms),norm_h=norms[0],norm_product=norms[1],
                certificate_error=error,min_lower=sum(norms)-error,gradient=gradient)


def verify_trial(pair,keys,witness):
    require(len(keys)==witness['dimension'],'complete declared basis')
    values=[int(v) for v in witness['coefficients']]
    den=int(witness['denominator'])
    rows,last=images(pair,keys)
    result=certificate(rows,keys,values,den)
    for key in ['energy','norm_h','norm_product','min_lower','certificate_error']:
        require(result[key]==F(witness[key]),f'exact reconstructed {key}')
    require(last==witness['max_product_time'],'full terminal support')
    require(result['certificate_error']<F(1,10**7),'informative certified finite minimum')
    return result,values,den,rows


def fold(keys0,values,lookup,n):
    out=[0]*len(lookup)
    for key,v in zip(keys0,values):out[lookup[evaluate_key(key,n)]]+=v
    return out


def verify_cut(n,a,toll,N,keys0,keys1,witness,previous=None):
    word=[x%2 for x in c.orbit(n,a,toll,N)]
    pair0=c.formal_pair(word,a,toll)
    pair1=tuple(c.evaluate(P,n) for P in pair0)
    require(pair1==c.direct_pair(c.orbit(n,a,toll,N),a,toll),'actual orbit versus formal specialization')
    ref,v0,den0,rows0=verify_trial(pair0,keys0,witness['reference'])
    del rows0
    actual,v1,den1,rows1=verify_trial(pair1,keys1,witness['actual'])
    lookup={key:i for i,key in enumerate(keys1)}
    trial=certificate(rows1,keys1,fold(keys0,v0,lookup,n),den0)
    require(trial['energy']-ref['energy']==F(witness['specialization_cost']),'signed specialization cost')
    interval=[ref['min_lower']-actual['energy'],ref['energy']-actual['min_lower']]
    require(interval==list(map(F,witness['source_gain_interval'])),'certified source-gain interval')
    if 'reoptimization_saving_interval' in witness:
        saving=[trial['energy']-actual['energy'],trial['energy']-actual['min_lower']]
        require(saving==list(map(F,witness['reoptimization_saving_interval'])),'full actual Schur-saving interval')
    if previous is not None:
        require(keys1[:len(previous['keys1'])]==previous['keys1'],'nested actual spaces')
        old=previous['values']+[0]*(len(keys1)-len(previous['values']))
        oldtrial=certificate(rows1,keys1,old,previous['denominator'])
        boundary=oldtrial['energy']-previous['result']['energy']
        saving=oldtrial['energy']-actual['energy']
        key='realized_saving' if 'realized_saving' in witness else 'realized_cumulative_saving'
        require(boundary==F(witness['boundary']) and saving==F(witness[key]),'complete signed return balance')
        require(previous['result']['energy']+boundary-saving==actual['energy'],'exact telescoping update')
    return dict(keys0=list(keys0),keys1=list(keys1),values=v1,denominator=den1,
                result=actual,pair=pair1,rows=rows1,N=N)


def fibre_case(data):
    n=int(data['n']);a=data['a'];toll=data['c']
    keys0=[(0,c.ONE)];keys1=[(0,c.ONE)];seen0=set(keys0);seen1=set(keys1)
    previous=None;out={}
    for witness in data['cuts']:
        N=witness['N'];word=[x%2 for x in c.orbit(n,a,toll,N)]
        for key in sorted(c.gradient(c.formal_pair(word,a,toll))):
            if key not in seen0:seen0.add(key);keys0.append(key)
            actual=evaluate_key(key,n)
            if actual not in seen1:seen1.add(actual);keys1.append(actual)
        result=verify_cut(n,a,toll,N,keys0,keys1,witness,previous)
        result.pop('rows')
        out[N]=result;previous=result
        print(f'Full fibres: source {n}, cut {N}, both norms and complete balance passed.',flush=True)
    return out


def circuit_case(data,bases):
    n=int(data['n']);a=data['a'];toll=data['c'];previous=None;out={}
    for witness in data['cuts']:
        N=witness['N'];base=bases[N]
        keys0=list(previous['keys0']) if previous else []
        keys1=list(previous['keys1']) if previous else []
        seen0=set(keys0);seen1=set(keys1)
        for key in base['keys0']:
            if key not in seen0:seen0.add(key);keys0.append(key)
        for key in base['keys1']:
            if key not in seen1:seen1.add(key);keys1.append(key)
        word=[x%2 for x in c.orbit(n,a,toll,N)];gens=generators(word,a,toll)
        for relation in witness['relations']:
            require(len(relation)==len(gens) and any(relation),'nonzero complete integer relation')
            pp=paths(gens,relation)
            require(evaluate_key(pp[0][-1],n)==evaluate_key(pp[1][-1],n),'actual endpoint coincidence')
            for path in pp:
                for key in path:
                    if key not in seen0:seen0.add(key);keys0.append(key)
                    actual=evaluate_key(key,n)
                    if actual not in seen1:seen1.add(actual);keys1.append(actual)
        result=verify_cut(n,a,toll,N,keys0,keys1,witness,previous)
        baseline=base['result']
        interval=[baseline['min_lower']-result['result']['energy'],baseline['energy']-result['result']['min_lower']]
        require(interval==list(map(F,witness['improvement_interval'])),'joined-space improvement interval')
        result.pop('rows');out[N]=result;previous=result
        print(f'Both circuit paths: source {n}, cut {N}, full endpoints and return passed.',flush=True)
    return out


def residual(pair,products):
    out=defaultdict(int)
    for P,U in zip(pair,products):
        reverse=[(t,c.invg(g),v) for (t,g),v in P.items()]
        for (t,g),v in U.items():
            for u,q,w in reverse:
                if t>u:c.add(out,(t-u,c.mulg(g,q)),v*w)
    return dict(out)


def residual_trial(seed,expected):
    pair=seed['pair'];keys=seed['keys1'];den=seed['denominator']
    p={key:v for key,v in zip(keys,seed['values']) if v}
    products=[c.multiply(P,p) for P in pair]
    require(F(sum(c.dot(U,U) for U in products),den**2)==F(expected['before']),
            'direct full polynomial seed norm')
    R=residual(pair,products);PR=[c.multiply(P,R) for P in pair]
    rho=c.dot(R,R);gamma=sum(c.dot(V,V) for V in PR)
    require(rho==int(expected['rho']) and gamma==int(expected['gamma']),'entire positive-time residual')
    require(sum(c.dot(U,V) for U,V in zip(products,PR))==rho,'residual inner-product identity')
    norms=[F(gamma*gamma*c.dot(U,U)-2*rho*gamma*c.dot(U,V)+rho*rho*c.dot(V,V),(den*gamma)**2)
           for U,V in zip(products,PR)]
    pnew=defaultdict(int,{key:gamma*v for key,v in p.items()})
    for key,v in R.items():c.add(pnew,key,-rho*v)
    require(pnew[0,c.ONE]==den*gamma,'residual repair normalization')
    direct=[c.multiply(P,pnew) for P in pair]
    require(norms==[F(c.dot(U,U),(den*gamma)**2) for U in direct],'direct complete repaired products')
    require(norms==[F(expected['norm_h']),F(expected['norm_product'])],'both repaired norms')
    require(sum(norms)==F(expected['energy']),'exact repaired total energy')
    require(F(expected['before'])-sum(norms)==F(rho*rho,den**2*gamma)==F(expected['saving']),
            'exact complete line-search saving')
    require(len(R)==expected['residual_terms'],'full residual support')
    require(max(t for U in direct for t,_ in U)==expected['max_product_time'],'all residual terminal coefficients')
    print(f'Full residual: source {expected["n"]}, cut {expected["N"]}, seed {expected["seed"]} passed.',flush=True)
