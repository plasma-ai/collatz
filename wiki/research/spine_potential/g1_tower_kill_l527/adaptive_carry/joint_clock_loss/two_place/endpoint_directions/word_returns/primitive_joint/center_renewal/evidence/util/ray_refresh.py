"""Fresh primitive rays from exact Euclidean cancellation of two residuals.

Every candidate is reconstructed on the same unchanged original word.
Small-word comparisons use the existing complete paid-price cover.
The other comparisons are explicitly finite center reconstructions.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import contextlib
import io
import json
import sys

BASE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(BASE/'packet_trees/evidence/util'))
sys.path.insert(0, str(BASE/'complete_centers/evidence/util'))
from common import records, hist, out, v, lg
from common import require
from center_grid import canonical, height
from complete_grid import cover, continuous_penalty

HERE = Path(__file__).resolve().parents[1] / 'output'


def core(z, N, S):
    f = F((1 << N)*z['b0'], 3**S*z['r0'])
    require(z['Q'] == f.numerator - f.denominator, "ray_refresh: z['Q'] == f.numerator - f.denominator")
    return (f.numerator, f.denominator)


def euclidean(a, b):
    """All nonzero Euclidean remainders, with exact signed coefficients.

    Include the two neighboring Bezout solutions to the final gcd. They
    are a specified repair to a sign-invalid terminal remainder, not an
    exhaustion of all lattice combinations.
    """
    require(a and b, 'ray_refresh: a and b')
    old = (abs(a), 1 if a > 0 else -1, 0)
    new = (abs(b), 0, 1 if b > 0 else -1)
    ans = [old, new]
    while new[0]:
        q = old[0]//new[0]
        nxt = tuple(old[k]-q*new[k] for k in range(3))
        old, new = new, nxt
        if new[0]:
            ans.append(new)
    d, u, w = old
    for shift in [-1, 1]:
        ans.append((d, u+shift*(b//d), w-shift*(a//d)))
    for r, u, w in ans:
        require(u * a + w * b == r, 'ray_refresh: u * a + w * b == r')
    return list(dict.fromkeys(ans))


def refresh(pair1, pair2):
    x1,y1 = pair1
    x2,y2 = pair2
    det = x1*y2-x2*y1
    require(det, 'ray_refresh: det')
    ans=[]
    for rem, a, b in euclidean(x1-y1, x2-y2):
        X, Y = a*x1+b*x2, a*y1+b*y2
        require(X - Y == rem, 'ray_refresh: X - Y == rem')
        if X < 0 and Y < 0:
            X,Y,a,b,rem=-X,-Y,-a,-b,-rem
        if X <= 0 or Y <= 0:
            ans.append(dict(valid=False, a=a,b=b,X=X,Y=Y,remainder=rem))
            continue
        require(gcd(a, b) == 1, 'ray_refresh: gcd(a, b) == 1')
        d=gcd(X,Y)
        require(det % d == 0, 'ray_refresh: det % d == 0')
        x,y=X//d,Y//d
        require(gcd(x, y) == 1 and x - y == rem // d, 'ray_refresh: gcd(x, y) == 1 and x - y == rem // d')
        require(rem % d == 0, 'ray_refresh: rem % d == 0')
        require(x <= (abs(a) * x1 + abs(b) * x2) // d, 'ray_refresh: x <= (abs(a) * x1 + abs(b) * x2) // d')
        ans.append(dict(valid=True,a=a,b=b,content=d,x=x,y=y,Q=x-y,
                        outQ=out(x-y), coefficient_height=max(abs(a),abs(b)),
                        determinant=det))
    return ans


def upper_margin(x,y,N,S):
    return min(v(x,2),N)+lg(3)*min(v(y,3),S)-lg(y)-lg(out(x-y))


finite=[]
total_algebra=0
for name,original,es in records():
    ms,ns,ss=hist(es)
    M=ms[0]
    for p in sorted({1,max(1,len(es)//2),max(1,len(es)-1)}):
        if p>=len(es):
            js=[p]
        else:
            js=sorted({p+1,len(es)})
        z0=canonical(M,ms[p],ns[p],ss[p],F(0),F(0))
        z1=canonical(M,ms[p],ns[p],ss[p],F(0),F(1))
        require(z0 and z1 and (not z0['zero']) and (not z1['zero']), "ray_refresh: z0 and z1 and (not z0['zero']) and (not z1['zero'])")
        seeds=[core(z0,ns[p],ss[p]),core(z1,ns[p],ss[p])]
        rs=refresh(*seeds)
        valid=[r for r in rs if r['valid']]
        for j in js:
            best=None
            best_unit=None
            for r in valid:
                R=F(r['x']*3**ss[j],r['y']*(1<<ns[j]))
                _,alpha=continuous_penalty(M,ms[j],R)
                # Original source, endpoint, or one continuous optimum.
                for A in sorted({F(M),F(ms[j])/R,alpha}):
                    q0,qj=A-M,R*A-ms[j]
                    z=canonical(M,ms[j],ns[j],ss[j],q0,qj)
                    require(z and (not z['zero']), "ray_refresh: z and (not z['zero'])")
                    require(core(z, ns[j], ss[j]) == (r['x'], r['y']), "ray_refresh: core(z, ns[j], ss[j]) == (r['x'], r['y'])")
                    g=2**min(v(r['x'],2),ns[j])*3**min(v(r['y'],3),ss[j])
                    require(z['W'] * g >= r['y'] * 2 ** ns[j] * out(r['Q']), "ray_refresh: z['W'] * g >= r['y'] * 2 ** ns[j] * out(r['Q'])")
                    total_algebra+=1
                    row=dict(**r,**{k:v for k,v in z.items() if k not in {'Q','x','y'}},
                             j=j,N=ns[j],S=ss[j],margin=ns[j]-lg(z['W']),
                             core_upper_margin=upper_margin(r['x'],r['y'],ns[j],ss[j]))
                    if best is None or row['W']<best['W']:
                        best=row
                    if out(r['Q'])==1 and (best_unit is None or row['W']<best_unit['W']):
                        best_unit=row
            summary=dict(name=name,p=p,j=j,seed_cores=seeds,
                         attempts=len(rs),positive=len(valid),
                         unit_outside=sum(r['outQ']==1 for r in valid),
                         best=best,best_unit=best_unit,
                         max_core_upper_margin=max(upper_margin(r['x'],r['y'],ns[j],ss[j]) for r in valid))
            finite.append(summary)
            print(name,p,j,'positive',len(valid),'unit',summary['unit_outside'],
                  'best',None if best is None else round(best['margin'],6),
                  'J-bound',round(summary['max_core_upper_margin'],6),flush=True)


complete=[]
for name,original,es in records():
    if name not in {'content_27','chronology_379','prefix_first_4099'}:
        continue
    ms,ns,ss=hist(es)
    M=ms[0]
    covers={}
    for p in range(1,len(ms)):
        threshold=1<<(ns[p]-2)
        if threshold*(ms[p]+1)>(M+1)*3**ss[p]:
            continue
        with contextlib.redirect_stdout(io.StringIO()):
            covers[p]=cover(name,M,ms[p],ns[p],ss[p])
    for p in range(1,len(ms)-1):
        old,nxt=covers.get(p),covers.get(p+1)
        if not old or not nxt or not old['witnesses']:
            continue
        oldcores={}
        for z in old['witnesses']:
            xy=core(z,ns[p],ss[p])
            if xy not in oldcores or z['W']<oldcores[xy]['W']:
                oldcores[xy]=z
        if len(oldcores)<2:
            continue
        seeds=sorted(oldcores,key=lambda xy:oldcores[xy]['W'])[:2]
        candidates=refresh(*seeds)
        fresh={(r['x'],r['y']):r for r in candidates if r['valid']}
        nextcores={}
        for z in nxt['witnesses']:
            xy=core(z,ns[p+1],ss[p+1])
            if xy not in nextcores or z['W']<nextcores[xy]['W']:
                nextcores[xy]=z
        candidates_with_price=[dict(**fresh[xy],center=nextcores[xy]) for xy in set(fresh)&set(nextcores)]
        best=min(candidates_with_price,key=lambda r:r['center']['W'],default=None)
        truly_new=[r for r in candidates_with_price if (r['x'],r['y']) not in oldcores]
        best_new=min(truly_new,key=lambda r:r['center']['W'],default=None)
        row=dict(name=name,p=p,seeds=seeds,old_ray_count=len(oldcores),
                 euclidean_attempts=len(candidates),positive_rays=len(fresh),
                 next_cheap_rays=len(nextcores),retained_cheap=len(candidates_with_price),
                 fresh_cheap=len(truly_new),best=best,best_new=best_new,
                 next_global=nxt['best'],
                 attains_global=best is not None and best['center']['W']==nxt['best']['W'])
        complete.append(row)
        print('COVER',name,p,'fresh',len(truly_new),'attains',row['attains_global'],flush=True)

(HERE/'ray_refresh.json').write_text(json.dumps(dict(algebra_checks=total_algebra,finite=finite,complete=complete),indent=2)+'\n')
print('exact canonical reconstructions',total_algebra,flush=True)
