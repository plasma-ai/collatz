"""Exact cyclic carry and carry-midpoint first tests; no uniform theorem."""
from collections import Counter
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
ROOT = Path(__file__).resolve().parents[7]
sys.path.insert(0, str(ROOT/'wiki/research/g0_cycles/nonaffine_words/native_traces/evidence/util'))
sys.path.insert(0, str(HERE))
from arithmetic import carry, conductor, decode, halves, literal, need
from first_tests import bool_word
from word_controls import rational_cycle


def tape_sum(w, r, h):
    bits = sum(([1]+[0]*(e-1) for e in w), [])
    A, R = sum(w), sum(w)//r
    offset = sum(w[:h])
    bits = (bits+bits)[offset:offset+A]
    tapes = [bits[j*R:(j+1)*R] for j in range(r)]
    sums = [sum(col) for col in zip(*tapes)]
    B = sum(s*2**i for i,s in enumerate(sums))
    return tapes, sums, B, R


def transduce(w, r, h, scale):
    tapes, sums, B, R = tape_sum(w,r,h)
    M = 2**R-1
    out = []
    # All cyclic integer solutions of scale*U = B-M*c0, 0<=U<=M.
    for c0 in range(-r, r+1):
        numer = B-M*c0
        if numer % scale or not 0 <= numer//scale <= M:
            continue
        U = numer//scale
        bs = [(U>>i)&1 for i in range(R)]
        c, cs = c0, [c0]
        for i in range(R):
            v = sums[i]+c-scale*bs[i]
            need(v % 2 == 0, 'literal carry row')
            c = v//2
            cs.append(c)
            recovered = scale*bs[i]+2*c-cs[-2]-sum(t[i] for t in tapes[1:])
            need(recovered == tapes[0][i], 'decorated inverse')
        need(c==c0, 'cyclic carry seam')
        f=bool_word(bs)
        out.append(dict(U=U, carry=cs, word=f))
    return out


def classify(f,d,m=3):
    if f is None:
        return dict(kind='zero')
    D=2**sum(f)-m**len(f)
    xs=rational_cycle(f,d,m)
    q=abs(D)//gcd(abs(D),carry(f,m))
    kind='negative' if xs[0]<0 else ('integer' if xs[0].denominator==1 else 'fractional')
    period=next(k for k in range(1,len(xs)+1) if len(xs)%k==0 and xs==xs[:k]*(len(xs)//k))
    return dict(kind=kind,word=f,q=q,anchor=str(xs[0]),K=period,
                nontrivial=not(m==3 and xs[0]==d))


def controls():
    bank=json.loads((ROOT/'wiki/research/g0_cycles/nonaffine_words/native_traces/evidence/assets/plus_sources.json').read_text())
    counts=Counter()
    examples={}
    midpoint=Counter()
    midpoint_examples={}
    for src in bank:
        w,d=src['word'],src['d']
        xs=literal(w,d)
        for h in halves(w):
            if not h['plus']:
                continue
            cut=h['cut']
            for name,scale in [('sum',1),('average',2)]:
                outputs=transduce(w,2,cut,scale)
                need(bool(outputs),'binary average exists')
                for o in outputs:
                    c=classify(o['word'],d)
                    key=name+'_'+c['kind']
                    counts[key]+=1
                    if key not in examples:
                        examples[key]=dict(d=d,source=w,cut=cut,**(o|c))
            sigma=h['cu']+h['cv']
            need(sigma%2==0,'odd carries average integrally')
            t,R=len(w)//2,sum(w)//2
            f=decode(sigma//2,t,R)
            key='decoded' if f else 'not_a_carry'
            midpoint[key]+=1
            if f:
                c=classify(f,d)
                midpoint[c['kind']]+=1
                need(c['kind']=='integer','mean admission from native source')
                # If the half carry really is the mean, the target anchor is
                # the exact mean of the two corresponding source phases.
                need(Fraction(c['anchor'])==(xs[cut]+xs[(cut+t)%len(w)])/2,
                     'literal midpoint value')
            if key not in midpoint_examples:
                midpoint_examples[key]=dict(d=d,source=w,cut=cut,mean=sigma//2,target=f)
    special=[]
    for name,w in [
        ('prime_original',[1]*12+[2,3,7]),
        ('prime_rank_repair',[1,2,1,2,1,2,2,1,1,2,2,2,1,1,3]),
        ('d191',[2,3,2,1,1,2,1,1,2,2,2,1,1,2,3,1,2,2,1,2,2,5,1,4]),
    ]:
        d=191 if name=='d191' else 2428309
        literal(w,d)
        for r in range(2,gcd(len(w),sum(w))+1):
            if len(w)%r or sum(w)%r:
                continue
            for h in range(len(w)):
                for nameop,scale in [('sum',1),('average',r)]:
                    outputs=transduce(w,r,h,scale)
                    special.append(dict(name=name,r=r,cut=h,op=nameop,
                        outputs=[o|classify(o['word'],d) for o in outputs]))
    return dict(counts=dict(counts),examples=examples,midpoint=dict(midpoint),
                midpoint_examples=midpoint_examples,special=special)


if __name__=='__main__':
    out=controls()
    (OUT/'carry_folds.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='special'},indent=2))
    print('special_summary',dict(Counter((r['name'],r['op'],
        o['kind']) for r in out['special'] for o in r['outputs'])))
    print('special_no_output',dict(Counter((r['name'],r['op'])
        for r in out['special'] if not r['outputs'])))
