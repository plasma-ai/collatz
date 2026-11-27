"""Targeted joint witness: positive <=3 donor reset packets; exact linear algebra.
No complete boundary-graph census is attempted.
"""
from fractions import Fraction as F
from itertools import combinations
from math import gcd,lcm
from pathlib import Path
import json
from arithmetic import carry,disc,orbit

def det(M):
    if len(M)==2:return M[0][0]*M[1][1]-M[0][1]*M[1][0]
    a,b,c=M[0];d,e,f=M[1];g,h,i=M[2]
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)

def egcd(a,b):
    if not b:return (abs(a),1 if a>0 else -1,0)
    g,x,y=egcd(b,a%b)
    return g,y,x-(a//b)*y

def positive_free(X,Z,D,mode):
    if not min(X)<Z<max(X):return None
    d0,d1,dz=X[0]-X[2],X[1]-X[2],Z-X[2]
    g,u,v=egcd(d0,d1);N=g//gcd(g,dz)
    if (sf6(N)!=1 if mode=='Z16' else gcd(N,D)!=1):return None
    for attempt in range(100):
        scale=N*dz//g
        aa,bb=u*scale,v*scale
        const=(aa,bb,N-aa-bb);slope=(d1//g,-d0//g,(d0-d1)//g)
        lo=None;hi=None;bad=False
        for c,s in zip(const,slope):
            if s>0:
                b=-((c-1)//s);lo=b if lo is None else max(lo,b)
            elif s<0:
                b=(c-1)//(-s);hi=b if hi is None else min(hi,b)
            elif c<1:bad=True
        if not bad and lo is not None and hi is not None and lo<=hi:
            t=(lo+hi)//2
            a=[F(c+s*t,N) for c,s in zip(const,slope)]
            if min(a)<=0 or sum(a)!=1 or sum(x*b for x,b in zip(X,a))!=Z:raise ValueError('free solution')
            return a
        N*=2
    raise ValueError('free positive construction needs a larger dyadic scale')

def solve(cols,rhs,D):
    r=len(cols);n=len(rhs)
    for rows in combinations(range(n),r):
        M=[[col[i] for col in cols] for i in rows];d=det(M)
        if not d:continue
        v=[]
        for j in range(r):
            N=[row[:] for row in M]
            for i,ri in enumerate(rows):N[i][j]=rhs[ri]
            v.append(F(det(N),d))
        if any(sum(v[j]*cols[j][i] for j in range(r))!=rhs[i] for i in range(n)):return None
        return v
    if r!=3:return None
    # Rank two: all donor columns lie on an affine line. Preserve the
    # complete allowed-denominator lattice instead of dropping its free parameter.
    X=[c[1] for c in cols];Z=rhs[1]
    a=F(X[1]-Z,X[1]-X[0]);b=1-a
    if any(a*cols[0][i]+b*cols[1][i]!=rhs[i] for i in range(n)):return None
    return positive_free(X,Z,D,'Z16') or positive_free(X,Z,D,'Rtarget')

def sf6(n):
    for p in (2,3):
        while n%p==0:n//=p
    return n

def search(w,v,k,maxblock=4,accept_all=False):
    l=len(w);lv=len(v);xs=orbit(w,k=k);zs=orbit(v,k=k);D=abs(disc(v));edges={};counts={}
    if any(x.denominator!=1 for x in xs+zs):raise ValueError('native labels must be integers')
    xs=[int(x) for x in xs];zs=[int(z) for z in zs]
    M=max(xs)
    for i in range(lv):
        for n in range(1,min(maxblock,lv)+1):
            t=tuple(v[(i+j)%lv] for j in range(n));Bt=sum(t);Ct=carry(t)
            cols=[]
            for p in range(l):
                u=tuple(w[(p+j)%l] for j in range(n))
                cols.append([1,xs[p],2**sum(u),carry(u)])
            rhs=[1,zs[i],2**Bt,Ct];found={}
            for r in (2,3):
                for ph in combinations(range(l),r):
                    al=solve([cols[p] for p in ph],rhs,1 if accept_all else D)
                    if al is None or min(al)<=0:continue
                    den=lcm(*(a.denominator for a in al))
                    mode='Z16' if sf6(den)==1 else ('Rtarget' if gcd(den,D)==1 else 'inadmissible')
                    if mode=='inadmissible' and not accept_all:continue
                    be=[a*F(cols[p][2],2**Bt) for a,p in zip(al,ph)]
                    zn=sum(b*xs[(p+n)%l] for b,p in zip(be,ph))
                    if zn!=zs[(i+n)%lv] or sum(be)!=1:raise ValueError('endpoint')
                    # Complete literal peak, actual native labels, including both endpoints.
                    path=[zs[i]]
                    for a in t:
                        xx=3*path[-1]+k
                        if xx%2**a or (xx>>a)%2==0:raise ValueError('valuation')
                        path.append(xx>>a)
                    if max(path)>=M:continue
                    found.setdefault(mode,dict(i=i,n=n,phases=ph,alpha=list(map(str,al)),beta=list(map(str,be)),den=den,t=t,peak=max(path)))
                if 'Z16' in found:break
            edges[i,n]=found
            counts[str(i)+','+str(n)]=list(found)
    def cycle(mode):
        # Repeated traversals are included: any directed cycle on target phases
        # is a compatible reset walk with a positive integral winding number.
        state={};stack=[];path=[];position={}
        def visit(i):
            state[i]=1;position[i]=len(stack);stack.append(i)
            for n in range(1,min(maxblock,lv)+1):
                e=edges[i,n]
                pick=e.get('Z16') or (e.get('Rtarget') if mode in ('Rtarget','positive') else None) or (e.get('inadmissible') if mode=='positive' else None)
                if pick is None:continue
                j=(i+n)%lv
                if state.get(j)==1:
                    packets=path[position[j]:]+[pick]
                    length=sum(p['n'] for p in packets)
                    if length%lv:raise ValueError('winding')
                    return dict(start=j,winding=length//lv,packets=packets)
                if state.get(j,0)==0:
                    path.append(pick);found=visit(j)
                    if found:return found
                    path.pop()
            stack.pop();state[i]=2
            return None
        for start in range(lv):
            if state.get(start,0)==0:
                found=visit(start)
                if found:return found
        return None
    ans=dict(w=w,v=v,k=k,Dtarget=D,source=xs,target=zs,maxblock=maxblock,counts=counts,Z16=cycle('Z16'),Rtarget=cycle('Rtarget'))
    if accept_all:ans['positive']=cycle('positive')
    return ans

def main():
    panels=[('H2',(1,1,1,1,3,1,2,1,2,3),(1,1,3,1,1,1,3,2,1,2),499),
            ('M17',(1,1,1,2,1,1,4),(1,2),-1),
            ('native29',(1,1,2,2,1,2,1,3,4),(2,),29),
            ('native5',(1,1,3),(1,2,2),5)]
    out={}
    for name,w,v,k in panels:
        r=search(w,v,k,4);out[name]=r
        print(name,json.dumps({key:r[key] for key in ('Z16','Rtarget')}),flush=True)
    (Path(__file__).resolve().parents[1] / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(out,indent=1))
if __name__=='__main__':main()
