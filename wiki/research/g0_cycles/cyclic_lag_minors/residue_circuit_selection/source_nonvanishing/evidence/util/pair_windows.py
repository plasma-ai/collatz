"""First tests of finite-root elimination and primitive phase-pair nonvanishing.

Five retained source words only. Exact intervals are independently computed
from the existing mass-bin proof. The source labels only replay certificates.
"""
from nonvanishing_paths import OUTPUT, ROOT, SUPPORT
from checks import require
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

ROOT = ROOT
HERE = OUTPUT
UTIL = SUPPORT
sys.path.insert(0,str(UTIL))
import circuit_paths
circuit_paths.OUTPUT = HERE
from audit import source, ASSET
from residue_circuits import shortcut
from refined_and_signed import mass_bins
from local_charges import affine_rows
from packing import context_residues
from native_circuits import from_bits, norm

sys.set_int_max_str_digits(0)


def local_residue(bits, R):
    p,s=1,0
    for j in range(R):
        if bits[j%len(bits)]:
            p,s=3*p,3*s+(1<<j)
    q=1<<R
    return -s*pow(p,-1,q)%q,q


def ceil(q):
    return -((-q.numerator)//q.denominator)


def log2floor(q):
    out=q.numerator.bit_length()-q.denominator.bit_length()
    if q < F(2)**out:
        out-=1
    require((F(2)**out <= q < F(2)**(out+1)), 'pair_windows: F(2)**out <= q < F(2)**(out+1)')
    return out


def test(name,w,left,right):
    D,odd=source(w)
    cut=min(range(len(w)),key=odd.__getitem__)
    wr=w[cut:]+w[:cut]
    D,odd=source(wr)
    bits=shortcut(wr)
    lo,hi=mass_bins(wr,16)
    require((lo < F(odd[0],D) < hi), 'pair_windows: lo < F(odd[0],D) < hi')
    # Deliberately retain a nonempty small candidate set; no exact source
    # rational is used in the precision or polynomial choice.
    R=max(1,log2floor(hi-lo)-1)
    r,q=local_residue(bits,R)
    ka,kb=ceil((lo-r)/q),int((hi-r)//q)
    nodes=[r+q*k for k in range(ka,kb+1)]
    require((1 <= len(nodes) <= 5), 'pair_windows: 1 <= len(nodes) <= 5')
    eliminated=[]
    for n in nodes:
        x=n
        for j in range(len(bits)):
            if x%2 != bits[j]:
                eliminated.append({'root':n,'reason':'parity','first_mismatch_row':j,
                    'label':x,'expected_bit':bits[j], 'complete_future_precision':j+1})
                break
            x=(3*x+1)//2 if x%2 else x//2
        else:
            require((x != n), 'an ordinary closed source would survive the filter')
            eliminated.append({'root':n,'reason':'closure','endpoint':x})
    future=max((r['complete_future_precision'] for r in eliminated if r['reason']=='parity'),default=R)
    if all(r['reason']=='parity' for r in eliminated):
        rr,qq=local_residue(bits,future)
        require((ceil((lo-rr)/qq)>int((hi-rr)//qq)), 'pair_windows: ceil((lo-rr)/qq)>int((hi-rr)//qq)')
    # The degree and entire denominator are part of the output charge.
    d=len(nodes)
    den=q**d*math.factorial(d)
    require((all(lo<=n<=hi for n in nodes)), 'pair_windows: all(lo<=n<=hi for n in nodes)')
    # Independent integral native values use the original source data only now.
    z=F(odd[0],D)
    p=F(1)
    for n in nodes:
        p*=z-n
    p/=den
    require((0<abs(p)<1), 'pair_windows: 0<abs(p)<1')
    root_test={'precision':R,'Q':q,'residue':r,'nodes':nodes,'degree':d,
        'denominator':str(den),'candidate_elimination':eliminated,
        'completed_future_precision':future,'interval':list(map(str,(lo,hi))),
        'filter_value_bits':[abs(p.numerator).bit_length(),p.denominator.bit_length()]}

    # Pairs are literal 2x2 evaluation minors of columns 1 and x.
    # Their nonvanishing follows from primitive closed-source labels being
    # distinct, rather than absence of an arbitrary integer polynomial root.
    indices=list(range(left,right+1))
    rows=affine_rows(bits,indices)
    # Scale both endpoint coordinates once. The pair loop then uses only
    # subtraction and integer comparisons, not huge repeated Fraction gcds.
    ends={i:(a*lo+b,a*hi+b) for i,(a,b) in rows.items()}
    scale=math.lcm(*(x.denominator for es in ends.values() for x in es))
    ends={i:tuple(int(scale*x) for x in es) for i,es in ends.items()}
    best=None
    best_num=best_mod=None
    rescued=[]
    # Exactly these twelve declared native precision pairs.
    for h,t in [(h,t) for h in (2,4,6,8) for t in (0,2,4)]:
        M=(1<<h)*3**t
        groups={}
        for i in indices:
            u,v,window=context_residues(bits,i,h,t)
            groups.setdefault((u,v),[]).append((i,window))
        for group in groups.values():
            for a,(i,wi) in enumerate(group):
                for j,wj in group[a+1:]:
                    if i%len(bits)==j%len(bits):
                        continue
                    height=max(abs(ends[i][k]-ends[j][k]) for k in (0,1))
                    if not height:
                        continue
                    improves=best is None or height*best_mod<best_num*M
                    strict=height<scale*M
                    if not (improves or strict):
                        continue
                    aa=rows[i][0]-rows[j][0]
                    bb=rows[i][1]-rows[j][1]
                    bound=F(height,scale*M)
                    if improves:
                        best_num,best_mod=height,M
                        rt=-bb/aa if aa else None
                        record={'phases':[i,j],'h':h,'t':t,'M':M,'bound':str(bound),
                            'zero':str(rt),'zero_in_integer_interval':rt is not None and rt.denominator==1 and lo<=rt<=hi,
                            'full_window':[min(0,wi[0],wj[0]),max(0,wi[1],wj[1])],
                            'a':str(aa),'b':str(bb)}
                        best=record
                    if strict and aa:
                        rt=-bb/aa
                        if rt.denominator==1 and lo<=rt<=hi:
                            rescued.append({'phases':[i,j],'h':h,'t':t,'bound':str(bound),'root':str(rt)})
    # Replay the best selected pair directly on the one closed source.
    value=F(best['a'])*z+F(best['b'])
    require((value and abs(value)/best['M']<=F(best['bound'])), "pair_windows: value and abs(value)/best['M']<=F(best['bound'])")
    best['strict']=F(best['bound'])<1
    return {'name':name,'K':len(wr),'A':len(bits),'zero_set':root_test,
        'primitive_pair_best':best,'rescued_integer_root_pairs':rescued}


data=json.loads(ASSET.read_text())
words={name:w for name,w,mu,c in data['sources']}
words.update({'long trial '+str(r['trial']):r['word'] for r in data['long']})
specs=[('original 306',0,24),('modified 306',-208,59),
    ('third 306',-168,96),('long trial 1',-610,20),('long trial 3',-46,22)]
out=[]
for name,left,right in specs:
    result=test(name,words[name],left,right)
    out.append(result)
    (HERE/'pair_windows.json').write_text(json.dumps(out,indent=2)+'\n')
    print(name, 'initial bits',result['zero_set']['precision'],
        'nodes',result['zero_set']['nodes'],
        'completed bits',result['zero_set']['completed_future_precision'],
        'pair bound',float(F(result['primitive_pair_best']['bound'])),
        'rescued pairs',len(result['rescued_integer_root_pairs']),flush=True)

# Every retained native/cleared interleaving is checked with its native map.
controls=[(name,shortcut(w),mu,c) for name,w,mu,c in data['sources'] if len(w)<=10]
controls += [('interleaving '+str(i+1),list(map(int,bits)),3,1)
    for i,bits in enumerate(data['controls']['short_interleaved_words'])]
r=data['controls']['high_control']
controls += [('offset 5077565',list(map(int,r['word'])),3,r['c'])]
nonzero=zeros=0
for name,bits,mu,c in controls:
    xs,forcing=from_bits(bits,mu,c)
    for i,x in enumerate(xs):
        for y in xs[i+1:]:
            if x==y:
                zeros+=1
            else:
                require((norm(x-y,mu)>=1), 'pair_windows: norm(x-y,mu)>=1')
                nonzero+=1
require((len(controls)==31 and controls[-1][3]==5077565), 'pair_windows: len(controls)==31 and controls[-1][3]==5077565')
(HERE/'pair_controls.json').write_text(json.dumps({'sources':31,
    'nonzero_native_pairs':nonzero,'equal_phase_pairs':zeros,
    'offset':5077565},indent=2)+'\n')
print('PASS 31 native/cleared controls:',nonzero,'nonzero pairs;',zeros,'zero pairs.')
