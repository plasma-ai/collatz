"""Complete scalar dictionary first test on grouped double-one return words."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import json
import sys

HERE = Path(__file__).resolve().parents[1]/'output'
ROOT = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
sys.path.insert(0,str(ROOT/'wiki/research/g0_cycles/recursive_denominator_targets/cyclic_anchors/evidence/util'))
from exact import data,compositions,smooth,require,root,rank,values,rotations


def decode(n,k,a):
    n=F(n)
    if n.denominator!=1 or n<=0 or n.numerator%2==0:
        return None
    n=int(n)
    out=[]
    for j in range(k-1):
        diff=n-3**(k-1-j)
        if diff<=0:
            return None
        e=(diff & -diff).bit_length()-1
        if e<1 or a-e<k-1-j:
            return None
        out.append(e)
        n=diff>>e
        a-=e
    if n!=1 or a<1:
        return None
    out.append(a)
    return tuple(out)


def scalar(words):
    ds=[data(w) for w in words]
    cells=[{data(t)[2]: t for t in compositions(k,a)} for k,a,_,_ in ds[:2]]
    n0,d0=ds[0][2:]
    n1,d1=ds[1][2:]
    det=n0*d1-n1*d0
    require(det != 0, 'independent two fixed points')
    found=[]
    examined=0
    for nt0,nt1 in product(cells[0],cells[1]):
        alpha=F(nt0*d1-nt1*d0,det)
        beta=F(n0*nt1-n1*nt0,det)
        if alpha<=0:
            continue
        examined+=1
        targets=[]
        for dsj in ds:
            nt=alpha*dsj[2]+beta*dsj[3]
            target=decode(nt,dsj[0],dsj[1])
            if target is None:
                break
            require(data(target)[:2]==dsj[:2] and data(target)[2]==nt,'independent literal decoding replay')
            targets.append(target)
        else:
            found.append({'alpha':str(alpha),'beta':str(beta),'targets':targets,
                          'smooth':smooth(alpha.denominator) and smooth(beta.denominator),
                          'strict_types':[j for j,t in enumerate(targets) if max(t)>2],
                          'positive_at_nine':9*alpha+beta>0})
    return {'source_words':words,'examined_pairs':examined,'solutions':found}


def main():
    s1,s2,s4=(1,1,2),(1,1,2,2),(1,1,2,2,2,2)
    if '--pairs' in sys.argv:
        words=[sum(p,()) for p in product((s1,s2,s4),repeat=2)]+[s4]
        ans=scalar(words)
        (HERE/'paired_returns.json').write_text(json.dumps(ans,indent=2)+'\n')
        print(json.dumps({'examined_pairs':ans['examined_pairs'],'solutions':len(ans['solutions']),
                         'smooth_solutions':sum(r['smooth'] for r in ans['solutions']),
                         'smooth_strict':sum(r['smooth'] and bool(r['strict_types']) for r in ans['solutions']),
                         'smooth_strict_maps':[(r['alpha'],r['beta']) for r in ans['solutions'] if r['smooth'] and r['strict_types']]},indent=2))
        return
    ans=scalar([s4,s1+s4,s2+s4])
    (HERE/'return_dictionaries.json').write_text(json.dumps(ans,indent=2)+'\n')
    print(json.dumps({'examined_pairs':ans['examined_pairs'],'solutions':len(ans['solutions']),
                      'smooth_solutions':sum(r['smooth'] for r in ans['solutions']),
                      'smooth_strict':sum(r['smooth'] and bool(r['strict_types']) for r in ans['solutions'])},indent=2))

    survivors=[r for r in ans['solutions'] if r['smooth']]
    stages=[]
    for depth in range(2,5):
        tests=[sum(p,())+s4 for p in product((s1,s2),repeat=depth)]
        stage=[]
        for r in survivors:
            al,be=F(r['alpha']),F(r['beta'])
            misses=[]
            for w in tests:
                k,a,n,d=data(w)
                t=decode(al*n+be*d,k,a)
                if t is None:
                    misses.append(''.join(map(str,w)))
            r=dict(r,misses=misses)
            stage.append(r)
        survivors=[r for r in stage if not r['misses']]
        stages.append({'depth':depth,'tested_source_words':tests,'survivors':len(survivors),
                       'strict_survivors':sum(bool(r['strict_types']) for r in survivors),
                       'rejected':[{k:r[k] for k in ('alpha','beta','misses')} for r in stage if r['misses']]})
        print('prefix depth',depth,'smooth survivors',len(survivors),'strict',stages[-1]['strict_survivors'])
        if not survivors:
            break
    (HERE/'return_extensions.json').write_text(json.dumps(stages,indent=2)+'\n')
    strict=[r for r in ans['solutions'] if r['smooth'] and r['strict_types']]
    tail_results=[]
    for n in range(1,9):
        survivors=[]
        for r in strict:
            al,be=F(r['alpha']),F(r['beta'])
            good=True
            for depth in range(3):
                for pp in product((s1,s2),repeat=depth):
                    w=sum(pp,())+s4*n;k,a,nn,dd=data(w)
                    if decode(al*nn+be*dd,k,a) is None:
                        good=False;break
                if not good:break
            if good:survivors.append((r['alpha'],r['beta']))
        tail_results.append({'closing_blocks':n,'max_prefix':2,'strict_survivors':survivors})
    require(not any(r['strict_survivors'] for r in tail_results),'longer tested closing runs do not give a scalar depth-two cover')
    (HERE/'return_tails.json').write_text(json.dumps(tail_results,indent=2)+'\n')
    mirror=[]
    for r in ans['solutions']:
        if not r['smooth']:continue
        al,be=F(r['alpha']),F(r['beta']);good=True;has_strict=False
        for flag in (0,1):
            for rr in range(15):
                w=s2*rr+s1*flag+s4;k,a,nn,dd=data(w)
                t=decode(al*nn+be*dd,k,a)
                if t is None:good=False;break
                has_strict|=max(t)>2
            if not good:break
        if good:mirror.append({'alpha':r['alpha'],'beta':r['beta'],'has_strict':has_strict})
    require(len(mirror)==11 and not any(r['has_strict'] for r in mirror),'reverse return first test leaves only non-strict maps')
    (HERE/'mirror_return_first_test.json').write_text(json.dumps(mirror,indent=2)+'\n')


if __name__=='__main__':
    main()
