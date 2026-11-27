"""Exact raw-pair obstruction, actual excursions and weighted past packing.

Called by evidence/main.py; all inputs are committed mathematical fixtures.
Uses exact integer arithmetic and raising checks, including under python -O.
"""

import json
import math
import sys
from collections import defaultdict
from pathlib import Path

EVIDENCE = Path(__file__).resolve().parents[1]
ROOT = next(p for p in EVIDENCE.parents if (p / 'pyproject.toml').is_file())
sys.path.insert(0, str(EVIDENCE/'util'))
sys.set_int_max_str_digits(0)
from phases import phases, require
from pairs import audit_pairs
from audit import orbit, strip23


def actual_prefix(y, c, h):
    values, word = [y], []
    for _ in range(h):
        z=3*y+c
        f=(z & -z).bit_length()-1
        require(f>=1,'nonodd seed')
        y=z>>f
        values.append(y); word.append(f)
    return values, word


def weighted_check(w, lengths):
    """The exact counting inequality applies to any distinct odd phases."""
    d,ns=phases(w)
    g=math.gcd(d,ns[0]);xs=[n//g for n in ns]
    require(len(set(xs))==len(w),'nonprimitive packing input')
    width=max(xs)-min(xs)
    rows=[]
    for length in lengths:
        groups=defaultdict(list)
        sums=[]
        for i in range(len(w)):
            past=tuple(w[(i-length+j)%len(w)] for j in range(length))
            sums.append(sum(past))
            if sum(past)<=13*length//8:
                groups[past].append(xs[i])
        require(sum(sums)==length*sum(w),'cyclic average failed')
        spacing=2*3**length
        for values in groups.values():
            require(all((x-values[0])%spacing==0 for x in values),'same-past spacing failed')
        count=sum(map(len,groups.values()))
        bound=math.comb(13*length//8,length)
        require(count<=bound*(1+width//spacing),'weighted packing failed')
        if 5*sum(w)<=8*len(w):
            require(65*count>=len(w),'Markov fraction failed')
        rows.append({'length':length,'good':count,'groups':len(groups),'language_bound':bound})
    return rows


def replay():
    original=list(map(int,json.loads((EVIDENCE/'assets/mod12_word.json').read_text())['word']))
    w=original[:]
    require(w[15517]!=w[15576],'swap is trivial')
    w[15517],w[15576]=w[15576],w[15517]
    require(len(w)==15601 and sum(w)==24727,'wrong source cell')
    d,ns,g,audit,seeds=audit_pairs(w)
    require(g==1,'wrong complete gcd')
    require((audit['R'], audit['all_pairs'], audit['checked_pairs']) ==
            (46, 121687800, 418443), 'all-pairs coverage changed')
    require(min(ns)>d,'source phases not all above the native unit')
    u=strip23(ns[15569]-ns[15583])
    require(u==(ns[15569]-ns[15583])//2**19,'wrong paid divisor')
    require(ns[15579]-ns[15593] == 2*3**10*u, 'shifted full divisor transport')
    require(u==audit['minimum_size'][0] and 35*d<u<36*d,'wrong all-pairs minimum')
    require(3584966651*d<10**8*u<3584966652*d,'wrong exact size interval')
    ys,f=actual_prefix(u//g,d//g,11)
    require(f==[1,3,1,2,2,1,3,1,3,2,4],'wrong actual excursion')
    c=d//g
    eps=ys[8]-ys[5]
    require(17*c<ys[5]<18*c and 16*c<ys[8]<17*c,'near-return endpoints')
    require(min(ys[5:9])>10*c and -185*c<100*eps<-184*c,'near-return inequalities')
    require(eps%2==0 and 5*ys[5]==31*c-32*eps,'exact 131 seam')
    require(2<sum(w)-len(w),'original primitive rank not strict')
    require(0<ys[11]<c and 97880981*c<10**8*ys[11]<97880982*c,'subunit crossing')
    require(min(ys[:11])>c,'claimed first crossing occurred earlier')
    _,nf=phases(f)
    require((ys[11]<<sum(f))==3**len(f)*ys[0]+c*nf[0],'whole-prefix transport')
    require(ys[2]<u//g,'raw seed set would remain closed')
    # Repetition pays every quantity by the same six-free factor.
    repeat=(1<<sum(w))+3**len(w)
    require(math.gcd(repeat,6)==1,'bad repetition factor')
    require(math.gcd(repeat*ns[0],repeat*d)==repeat*g,'repetition gcd')
    require(strip23(repeat*(ns[15569]-ns[15583]))==repeat*u,'repetition seed')
    old_d,old_ns=phases(original)
    old_g=math.gcd(old_d,old_ns[0])
    require(old_d==d and old_g==1,'changed baseline divisor')
    old_u=strip23(old_ns[15549]-old_ns[15569])
    require(old_u==(old_ns[15549]-old_ns[15569])//2**22,'wrong baseline pair')
    old_ys,old_f=actual_prefix(old_u,old_d,11)
    require(old_f==[3,1,1,2,1,3,1,3,1,1,5],'wrong baseline excursion')
    require(0<old_ys[-1]<old_d and min(old_ys[:-1])>old_d,'baseline first crossing')
    # Exact positive-unit check making A/K<8/5 available to every
    # nontrivial ordinary source, without an external numerical floor.
    small=[]
    for start in range(1,33,2):
        y=start; visited=set(); h=0
        while y!=1:
            require(y not in visited,'unexpected small positive cycle')
            visited.add(y)
            z=3*y+1;y=z>>((z&-z).bit_length()-1);h+=1
        small.append([start,h])
    require(100**5<2**8*33**5,'wrong ordinary mean threshold')
    require(13**13<3**8*8**8*5**5,'word count growth is not below three')
    fixtures=ROOT/'wiki/research/g0_cycles/integral_return_folding/evidence/assets/binary_targets.json'
    checked=0
    initial_subunits=0
    repeated=0
    for cell in json.loads(fixtures.read_text()):
        for item in cell['classes']:
            source=item['source']
            p=next(p for p in range(1,len(source)+1)
                   if len(source)%p==0 and source==source[:p]*(len(source)//p))
            ds,ns_source=phases(source)
            dr,nr=phases(source[:p])
            gs=math.gcd(ds,ns_source[0]);gr=math.gcd(dr,nr[0])
            factor,rem=divmod(ds,dr)
            require(rem==0 and math.gcd(factor,6)==1 and gs==factor*gr,
                    'complete repeated gcd payment')
            require(all(n==factor*nr[i%p] for i,n in enumerate(ns_source)),
                    'complete repeated numerator payment')
            pair=min((strip23(nr[j]-nr[i]),i,j)
                     for i in range(p) for j in range(i+1,p))
            ur,i,j=pair
            require(0<ur<dr and ur%gr==0, 'retained initial subunit seed')
            require(strip23(ns_source[j]-ns_source[i])==factor*ur,
                    'repeated raw seed payment')
            require(ur//gr == factor*ur//gs and dr//gr == ds//gs,
                    'changed native seed or forcing')
            initial_subunits+=1; repeated+=len(source)>p
            for word in [item['source'],item['target']]:
                p=next(p for p in range(1,len(word)+1) if len(word)%p==0 and word==word[:p]*(len(word)//p))
                weighted_check(word[:p],[1,2,4,8,16]);checked+=1
    require((initial_subunits,repeated)==(206,38),'retained presentation coverage')
    nonbinary=list(map(int,'111111324'))
    weighted_check(nonbinary,[1,2,4,8,16])
    dn,nn=phases(nonbinary)
    require(min(strip23(nn[j]-nn[i]) for i in range(len(nn))
                for j in range(i+1,len(nn)))<dn,'nonbinary subunit seed')
    controls=[orbit(q,c,x) for q,c,x in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17),
                                         (3,1,-1),(3,1,-5),(3,1,-17),(3,1,1)]]
    require(phases([2,2])==(7,[7,7]),'lost excluded 22 boundary')
    out={'source':{'K':len(w),'A':sum(w),'G':g,'swapped_positions':[15517,15576]},
         'all_pairs':audit['all_pairs'],'checked_pairs':audit['checked_pairs'],'R':audit['R'],
         'minimum_interval':['35.84966651','35.84966652'],
         'near_word':f[5:8],'near_E':2,'source_E':sum(w)-len(w),
         'subunit_word':f,'subunit_E':sum(f)-len(f),'prefix_N':nf[0],
         'subunit_endpoint_interval':['0.97880981','0.97880982'],
         'baseline_subunit_word':old_f,
         'small_positive_starts':small,'weighted_packing_inputs':checked+1,
         'initial_subunit_presentations':initial_subunits,'repeated_presentations':repeated,
         'controls':controls}
    return out
