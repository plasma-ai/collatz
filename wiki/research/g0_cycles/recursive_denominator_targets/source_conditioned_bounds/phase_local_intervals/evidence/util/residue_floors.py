"""Exact conductor, return-rank, dyadic floor and localization witnesses.

Called by evidence/main.py; all inputs are committed mathematical fixtures.
Uses exact integer arithmetic and raising checks, including under python -O.
"""

import json
import math
import sys
from pathlib import Path

EVIDENCE = Path(__file__).resolve().parents[1]
ROOT = next(p for p in EVIDENCE.parents if (p / 'pyproject.toml').is_file())
sys.path.insert(0,str(EVIDENCE/'util'))
from phases import phases, require
from audit import strip23, orbit


def primitive(w):
    return next(w[:p] for p in range(1,len(w)+1)
                if len(w)%p==0 and w==w[:p]*(len(w)//p))


def native(w):
    d,ns=phases(w)
    g=math.gcd(d,ns[0])
    require(d>0 and len(set(ns))==len(w),'nonprimitive or nonpositive source')
    c=d//g;xs=[n//g for n in ns]
    require(all(x%2 and math.gcd(x,c)==1 for x in xs),'wrong native phases')
    return d,ns,g,c,xs


def trace(seed,c,cap=2048):
    y=seed;values=[y];word=[];seen={y:0}
    for _ in range(cap):
        z=3*y+c;f=(z&-z).bit_length()-1
        require(f>=1,'seed not odd')
        y=z>>f
        require(math.gcd(y,c)==math.gcd(seed,c),'orbit changed its conductor gcd')
        values.append(y);word.append(f)
        if y in seen:
            return values,word,seen[y]
        seen[y]=len(values)-1
    raise ArithmeticError('finite witness did not return')


def first_floor(y,c):
    for n in range(1,1+y.bit_length()+c.bit_length()):
        r=y*pow(c,-1,1<<n)%(1<<n)
        if r*c>y:
            return n,r
    raise ArithmeticError('noninteger witness lacked a floor')


def actual_prefix(y,c,f):
    for e in f:
        z=3*y+c
        require((z&-z).bit_length()-1==e,'wrong exact prefix')
        y=z>>e
    return y


def mass_counts(w,length):
    d,ns,g,c,xs=native(w)
    minimum=min(xs)
    low={i for i,x in enumerate(xs) if x<=2*minimum}
    good={i for i in range(len(w))
          if sum(w[(i-length+j)%len(w)] for j in range(length))<=13*length//8}
    return {'K':len(w),'A':sum(w),'length':length,'G':g,
            'minimum_integer_part':minimum//c,
            'low_count':len(low),'good_count':len(good),
            'intersection':len(low&good)}


def replay():
    data=ROOT/('wiki/research/g0_cycles/recursive_denominator_targets/'
               'source_conditioned_bounds/evidence/assets/native_cycles.json')
    unique={}
    for record in json.loads(data.read_text()):
        w=primitive(record['word'])
        if max(w)>2 or sum(w)==2*len(w) or (1<<sum(w))<=3**len(w):continue
        d,ns,g,c,xs=native(w)
        unique[c,tuple(w)]=(w,c,xs)
    guarded=sum(min(xs)>=33*c for w,c,xs in unique.values())
    require(guarded==0,'guarded native coverage changed: inspect new inputs')
    checked=0
    for w,c,xs in unique.values():
        for i in range(len(w)):
            s=0
            for p in range(1,len(w)):
                s+=w[(i+p-1)%len(w)]
                j=(i+p)%len(w)
                y=strip23(xs[j]-xs[i])
                require(math.gcd(y,c)==math.gcd((1<<s)-3**p,c),'arc gcd identity')
                if p==1:
                    require(math.gcd(y,c)==1,'binary adjacent seed not coprime')
                checked+=1
    require((len(unique), checked)==(22,1070),'retained native arc coverage')
    # A source-paid seed can avoid the subunit region indefinitely.
    d,ns,g,c,xs=native([1,2,2])
    require(c==5 and xs==[23,37,29],'first source')
    y=strip23(xs[1]-xs[0]);require(y==7,'first seed')
    values,word,start=trace(y,c)
    require(values==[7,13,11,19,31,49,19] and start==3,'first complete orbit')
    require(min(values)>c,'first orbit became subunit')
    require(word==[1,2,1,1,1,3],'first orbit word')
    target=word[start:]
    require((sum(target)-len(target),sum(e>1 for e in target))==(2,1),'strict target rank')
    require(sum(word)-len(word)==3,'transient charge counterexample')
    require(first_floor(y,c)==(2,3),'7/5 dyadic floor')
    first={'source_word':[1,2,2],'c':c,'seed':y,'orbit':values,'word':word,
           'loop_start':start,'target_word':target,'first_floor':[2,3]}
    # A smaller seed can instead enter a higher-rank cycle.
    d,ns,g,c,xs=native([1,1,2,2,2])
    require(c==13 and xs==[283,431,653,493,373],'second source')
    require(min(xs)<33*c,'counterexample scope changed')
    y=strip23(xs[3]-xs[0]);require(y==35 and c<y<min(xs),'second seed')
    values,word,start=trace(y,c)
    target=word[start:]
    trank=(sum(target)-len(target),sum(e>1 for e in target),min(values[start:]))
    require(trank==(9,5,131) and min(values)>c,'higher-rank cycle witness')
    require(first_floor(y,c)==(2,3),'35/13 dyadic floor')
    second={'source_word':[1,1,2,2,2],'source_rank':[3,3,283],'c':c,
            'seed':y,'orbit':values,'word':word,'loop_start':start,'target_rank':trank}
    # Exact unit arrival is already possible on a complete nonbinary source.
    d,ns,g,c,xs=native([1,1,3])
    require(c==5 and xs==[19,31,49] and strip23(xs[2]-xs[0])==c,'unit seed')
    require(actual_prefix(c,c,[2])==c,'unit does not stay unit')
    large=list(map(int,json.loads((EVIDENCE/'assets/mod12_word.json').read_text())['word']))
    floors=[]
    for label,pair,f in [('baseline',(15549,15569),[3,1,1,2,1,3,1,3,1,1,5]),
                         ('swapped',(15569,15583),[1,3,1,2,2,1,3,1,3,2,4])]:
        if label=='swapped':large[15517],large[15576]=large[15576],large[15517]
        d,ns,g,c,xs=native(large)
        y=strip23(xs[pair[0]]-xs[pair[1]])
        endpoint=actual_prefix(y,c,f)
        require(0<endpoint<c,'stress prefix not subunit')
        n=sum(f)+1;r=y*pow(c,-1,1<<n)%(1<<n)
        require(r*c>y and actual_prefix(r,1,f)>=1,'subunit-to-floor implication')
        expected=(4,13) if label=='baseline' else (10,531)
        require(first_floor(y,c)==expected,'first floor changed')
        floors.append({'source':label,'first_floor':expected,'prefix_floor':[n,r]})
    short=mass_counts([1]*17+[2]*24,16)
    long=mass_counts(large,16)
    require(short['good_count']==22 and short['low_count']==4 and short['intersection']==0,
            'short low-band localization witness')
    require(long['good_count']==7949 and long['low_count']==10 and long['intersection']==0,
            'long low-band localization witness')
    require(short['G']==long['G']==1 and short['minimum_integer_part']==174
            and 5*short['A']<8*short['K'], 'short source minimum and mean')
    require(long['minimum_integer_part']==260220 and 5*long['A']<8*long['K'],
            'lost strong minimum or low mean')
    controls=[orbit(q,c,x) for q,c,x in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17),
                                        (3,1,-1),(3,1,-5),(3,1,-17),(3,1,1)]]
    require(phases([2,2])==(7,[7,7]),'lost 22 boundary')
    out={'binary_native_inputs':len(unique),'minimum_guarded_inputs':guarded,
         'arc_gcd_checks':checked,
         'subunit_not_necessary':first,'nonstrict_return':second,
         'unit_source':{'word':[1,1,3],'c':5,'phases':[19,31,49],'seed':5},
         'floors':floors,'weighted_localization':[short,long],'controls':controls}
    return out
