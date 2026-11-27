"""Exact complete quotient bodies, native cuts and full primitive prices.

All output is rebuilt under the ignored evidence output directory. Finite tests do not prove an eventual
bound. Circuits enumerate every vertex of the weighted contact l1 ball;
their two-dimensional hull retains every image and every zero-image lift.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm, isqrt
from pathlib import Path
import json
from flint import fmpz_mat, fmpq_mat

from common import OUT,check

def rat(x): return F(str(x))
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def det2(x,y): return x[0]*y[1]-x[1]*y[0]
def require(test, msg):
    check(test,msg)

def path(p,q,s,steps):
    ys,w=[s],[]
    for _ in range(steps):
        e=-ys[-1]%q
        require(e<=1,'ordinary admissible binary step')
        w.append(e)
        ys.append((p*ys[-1]+(p-q)*e)//q)
    return ys,w

def kernel(H):
    n=len(H[0]); r=len(H)
    mat=fmpz_mat([[H[j][i] for j in range(r)]+[int(i==j) for j in range(n)] for i in range(n)])
    red=mat.hnf()
    return [[int(red[i,r+j]) for j in range(n)] for i in range(n)
            if not any(red[i,j] for j in range(r))]

def hull(points):
    pts=sorted(set(points))
    def cross(o,a,b): return det2((a[0]-o[0],a[1]-o[1]),(b[0]-o[0],b[1]-o[1]))
    lo=[];hi=[]
    for seq,part in ((pts,lo),(pts[::-1],hi)):
        for p in seq:
            while len(part)>=2 and cross(part[-2],part[-1],p)<=0: part.pop()
            part.append(p)
    return lo[:-1]+hi[:-1]

class Body:
    def __init__(self,label,H,images,weights,K,original,metadata):
        self.label=label; self.H=H; self.images=images;self.weights=list(map(F,weights))
        self.K=K;self.original=original;self.metadata=metadata
        self.n=len(weights);self.r=len(H)
        require(fmpq_mat(H).rank()==self.r,'independent complete constraints')
        self.basis=kernel(H)
        require(len(self.basis)==self.n-self.r,'saturated kernel dimension')
        self.lattice=[[dot(b,v) for v in images] for b in self.basis]
        require(all(F(t).denominator==1 for v in self.lattice for t in v),'integer normalized image')
        self.lattice=[[int(t) for t in v] for v in self.lattice]
        require(fmpz_mat(self.lattice).rank()==2,'both original coordinates retained')
        self.hnf=[[int(t) for t in row] for row in fmpz_mat(self.lattice).hnf().tolist() if any(row)]
        lifts={};self.supports=0
        for supp in combinations(range(self.n),self.r+1):
            small=[[H[i][j] for j in supp] for i in range(self.r)]
            cof=[(-1)**j*int(fmpz_mat([row[:j]+row[j+1:] for row in small]).det()) for j in range(self.r+1)]
            if not any(cof): continue
            self.supports+=1
            row=[F(0)]*self.n
            for j,c in zip(supp,cof): row[j]=F(c)
            price=dot(list(map(abs,row)),self.weights)
            row=[x/price for x in row]
            require(all(dot(row,h)==0 for h in H),'circuit contact')
            pt=tuple(dot(row,v) for v in images)
            if pt==(0,0):continue
            lifts[pt]=row
            lifts[tuple(-x for x in pt)]=[-x for x in row]
        self.vertices=hull(lifts)
        require(len(self.vertices)>=4,'nondegenerate image body')
        self.lifts=[lifts[v] for v in self.vertices]
        self.facets=[]
        for v,w in zip(self.vertices,self.vertices[1:]+self.vertices[:1]):
            d=det2(v,w)
            require(d>0,'origin interior, positive orientation')
            f=((w[1]-v[1])/d,(v[0]-w[0])/d)
            require(dot(f,v)==dot(f,w)==1,'supporting facet equality')
            require(all(dot(f,z)<=1 for z in lifts),'all circuits lie in facet')
            self.facets.append(f)
        self.radial=1/max(v[1] for v in self.vertices)
        self.C=self.norm((1,0))
        top=max(v[1] for v in self.vertices)
        xp=next(v[0]/v[1] for v in self.vertices if v[1]==top)
        below=2*((xp.numerator//xp.denominator-1)//2)+1
        self.unit_rounding=min((self.norm((u,1)),u) for u in (below,below+2))

    def norm(self,x): return max(dot(f,x) for f in self.facets)

    def lift(self,x):
        price=self.norm(x)
        require(price>0,'nonzero target')
        point=tuple(F(z)/price for z in x)
        for i,f in enumerate(self.facets):
            if dot(f,point)!=1:continue
            j=(i+1)%len(self.vertices); v,w=self.vertices[i],self.vertices[j]
            axis=0 if v[0]!=w[0] else 1
            t=(point[axis]-w[axis])/(v[axis]-w[axis])
            require(0<=t<=1,'boundary segment coefficient')
            row=[price*(t*a+(1-t)*b) for a,b in zip(self.lifts[i],self.lifts[j])]
            require(all(dot(row,h)==0 for h in self.H),'full lifted contact')
            require(tuple(dot(row,v) for v in self.images)==tuple(x),'both lifted images')
            require(dot(list(map(abs,row)),self.weights)==price,'exact primal-dual norm')
            return row
        raise ValueError('no boundary lift')

    def paid(self,x):
        u,v=x
        require(u%2 and v%2 and gcd(u,v)==1,'primitive native odd coset')
        row=self.lift(x);D=lcm(*(t.denominator for t in row))
        integer=[int(D*t) for t in row]
        slope=dot(integer,self.images[0]); value=2**self.K*dot(integer,self.images[1])
        pair=[int(slope),int(value-self.original*slope)]
        g=gcd(*pair)
        require(g==D,'entire affine gcd equals minimal clearing')
        require(gcd(*integer)==1,'coefficient-primitive clearing')
        primitive=[p//g for p in pair]
        V=dot(primitive,[self.original,1])
        require(V==2**self.K*v,'full primitive value')
        require((abs(V)&-abs(V)).bit_length()-1==self.K,'actual native conductor')
        return dict(image=x,row=row,clearing=D,integer_row=integer,raw_pair=pair,
                    full_gcd=g,primitive_pair=primitive,value=V,price=self.norm(x),actual_K=self.K,
                    guaranteed_K=self.K-(g&-g).bit_length()+1)

    def gram(self):
        B=fmpq_mat(self.basis)
        diag=fmpq_mat([[str(self.weights[i]**2) if i==j else 0 for j in range(self.n)] for i in range(self.n)])
        M=fmpq_mat(self.lattice)
        G=(M.transpose()*(B*diag*B.transpose()).inv()*M).inv()
        return [[rat(G[i,j]) for j in range(2)] for i in range(2)]

    def minimum(self):
        gram=self.gram();bb=[[1,0],[0,1]]
        def inner(x,y):return dot(x,[dot(r,y) for r in gram])
        for _ in range(1000):
            x=inner(bb[0],bb[1])/inner(bb[0],bb[0]);m=(2*x.numerator+x.denominator)//(2*x.denominator)
            bb[1]=[y-m*x for x,y in zip(bb[0],bb[1])]
            if inner(bb[1],bb[1])<inner(bb[0],bb[0]):bb.reverse()
            else:break
        else:raise ValueError('Gauss loop')
        require(abs(det2(*bb))==1,'image integer unimodular change')
        def image(x,z):return tuple(x*a+z*b for a,b in zip(*bb))
        seeds=[]
        for x,z in product(range(-3,4),repeat=2):
            u,v=image(x,z)
            if u%2 and v%2:seeds.append((self.norm((u,v)),u,v))
        best=min(seeds)
        a=inner(bb[0],bb[0]);b=inner(bb[0],bb[1]);c=inner(bb[1],bb[1]);d=a*c-b*b
        T=best[0];bounds=[T*T*c/d,T*T*a/d]
        bx,bz=[isqrt(t.numerator//t.denominator) for t in bounds]
        require((2*bx+1)*(2*bz+1)<1000000,'bounded complete image rectangle')
        count=0
        for x,z in product(range(-bx,bx+1),range(-bz,bz+1)):
            if a*x*x+2*b*x*z+c*z*z>best[0]**2:continue
            u,v=image(x,z)
            if not(u%2 and v%2):continue
            count+=1;best=min(best,(self.norm((u,v)),u,v))
        if best[2]<0:best=(best[0],-best[1],-best[2])
        self.opt=self.paid(best[1:]);self.opt['rectangle']=[bx,bz];self.opt['images_checked']=count
        return self.opt

    def record(self):
        return dict(label=self.label,metadata=self.metadata,K=self.K,original=self.original,
                    rank=self.r,dimension=len(self.basis),image_hnf=self.hnf,
                    circuits_enumerated=self.supports,vertices=self.vertices,vertex_lifts=self.lifts,
                    facets=self.facets,radial=self.radial,C=self.C,unit_rounding=self.unit_rounding,minimum=self.opt)

def state_body(label,p,q,s,chart,R,k,steps):
    ys,w=path(p,q,s,steps);a,b,h=chart;ho=h//(h&-h)
    H=[[w[j+i] for j in range(R+1)] for i in range(k)]
    images=[[a*p**j*q**(R-j) for j in range(R+1)],[F(ho*y,q**k) for y in ys[:R+1]]]
    weights=images[1]
    K=(R+k)*(q.bit_length()-1)+(h&-h).bit_length()-1
    original=(h*s-b)//a
    require(a*original+b==h*s,'exact native chart')
    meta=dict(kind='state',p=p,q=q,source=s,chart=chart,R=R,k=k,steps=R+k,
              word=w[:R+k],states=ys[:R+k+1],endpoint=ys[R+k])
    return Body(label,H,images,weights,K,original,meta)

def polynomial_body(label,p,q,s,chart,d,steps):
    ys,w=path(p,q,s,steps);a,b,h=chart;ho=h//(h&-h);c=p-q
    H=[[w[j-i] if 0<=j-i<len(w) else 0 for i in range(d+1)]+[-int(i==j) for i in range(d+1)] for j in range(2*d)]
    alpha=[p**(d+1-i)*q**i for i in range(d+1)]
    eta=[c*p**(d-i)*q**i for i in range(d+1)]
    images=[[a*t for t in alpha]+[0]*(d+1),[F(ho*s*t,q**(2*d)) for t in alpha]+[F(ho*t,q**(2*d)) for t in eta]]
    K=2*d*(q.bit_length()-1)+(h&-h).bit_length()-1
    return Body(label,H,images,images[1],K,(h*s-b)//a,
                dict(kind='polynomial',p=p,q=q,source=s,chart=chart,d=d,steps=2*d,word=w[:2*d],endpoint=ys[2*d]))

def compare(old,new):
    dk=new.K-old.K
    def comp(scale):
        old_to_new=max((new.norm((scale*v[0],v[1])),i) for i,v in enumerate(old.vertices))
        new_to_old=max((old.norm((v[0]/scale,v[1])),i) for i,v in enumerate(new.vertices))
        return dict(new_over_old=old_to_new,old_over_new=new_to_old)
    return dict(old=old.label,new=new.label,delta_K=dk,
                same_normalized_images=comp(F(1)),same_physical_pairs=comp(F(2**dk)),
                minimum_ratio=new.opt['price']/old.opt['price'],radial_ratio=new.radial/old.radial,
                old_winner_at_new_native_conductor=new.paid(old.opt['image']),
                new_winner_at_old_native_conductor=old.paid(new.opt['image']))

def encode(x):
    if isinstance(x,F):return str(x)
    raise TypeError(type(x))

def affine_minima(constraints,weights,targets):
    r=len(constraints);n=len(weights)
    require(fmpq_mat([[str(x) for x in row] for row in constraints]).rank()==r,'augmented independent features')
    bases=[]
    for support in combinations(range(n),r):
        mat=fmpq_mat([[str(row[j]) for j in support] for row in constraints])
        if mat.det():bases.append((support,mat.inv()))
    out=[]
    for target in targets:
        rhs=fmpq_mat([[str(x)] for x in target]);sol=[]
        for support,inv in bases:
            vals=inv*rhs
            row=[F(0)]*n
            for j,pos in enumerate(support):row[pos]=rat(vals[j,0])
            cost=dot(list(map(abs,row)),weights)
            sol.append((cost,row))
        best=min(sol)
        require(all(dot(best[1],h)==t for h,t in zip(constraints,target)),'exact augmented fiber')
        out.append(best)
    return dict(bases=len(bases),rank=r,solutions=out)

def main():
    records=[];comparisons=[]
    for tag,p,q,s,chart in [('native',9,8,891711488,(1,5,2)),('control',3,2,1,(1,0,1))]:
        bodies=[]
        for R,k in [(8,4),(12,6)]:
            body=state_body(f'{tag}_{R+k}',p,q,s,chart,R,k,18)
            body.minimum();bodies.append(body);records.append(body.record())
            print(body.label,'facets',len(body.vertices),'min',body.opt['price'],float(body.opt['price']),
                  'radial',body.radial,'image',body.opt['image'],'gcd',body.opt['full_gcd'],flush=True)
        comparisons.append(compare(*bodies))
        old,new=bodies
        if tag=='native':
            ys,w=path(p,q,s,18)
            # Best old-supported repair, with the new conductor normalization.
            # Padding the affine formula does not itself earn new precision:
            # every actual value and every binary part of the gcd is checked.
            H=[[w[j+i] for j in range(old.n)] for i in range(6)]
            restricted=Body('native_18_old_support',H,
                [new.images[0][:old.n],new.images[1][:old.n]],new.weights[:old.n],
                new.K,new.original,dict(kind='state_restricted',available_steps=18,support_max=8,k=6))
            restricted.minimum();records.append(restricted.record())
            comparisons.append(compare(restricted,new))
            # Exact image-zero correction space. Its two new feature coordinates
            # measure what the old two-dimensional quotient has forgotten.
            constraints=old.H+[old.images[0],ys[:old.n]]
            corr=Body('native_old_zero_image_new_features',constraints,H[4:],old.weights,
                      0,0,dict(kind='correction',old_steps=12,new_columns=[4,5]))
            oldrow=old.opt['row'];residual=[dot(oldrow,h) for h in H[4:]]
            corrrow=corr.lift([-t for t in residual])
            repaired=[a+b for a,b in zip(oldrow,corrrow)]
            require(all(dot(repaired,h)==0 for h in H),'old-image correction kills new contacts')
            require(tuple(dot(repaired,v) for v in old.images)==tuple(old.opt['image']),'entire original image preserved')
            repair=dict(old_residual=residual,correction_price=corr.norm(residual),
                        correction_row=corrrow,repaired_row=repaired,
                        repaired_price=dot(list(map(abs,repaired)),old.weights),
                        correction_vertices=corr.vertices,correction_facets=corr.facets,
                        correction_image_lattice=corr.hnf,
                        correction_kernel_rank=len(corr.basis),
                        restricted_minimum=restricted.opt,
                        restricted_to_complete_price=restricted.opt['price']/new.opt['price'])
            M=[];previous=F(0)
            for coeff in corrrow[:-1]:
                previous=(q*previous-coeff)/p;M.append(previous)
            require(q*M[-1]==corrrow[-1],'complete rational-root factorization')
            features=[dot(M,w[i:i+len(M)]) for i in range(7)]
            require(features[:5]==[0]*5,'source-zero quotient has k+1 old contacts')
            require([q*features[i+1]-p*features[i] for i in (4,5)]==[-x for x in residual],
                    'exact q-adic triangular discrepancy law')
            repair['source_zero_factor']=M;repair['source_zero_factor_features']=features
            augmented=H+old.images
            targets=[[dot(row[:old.n],h) for h in augmented] for row in new.lifts]
            fibers=affine_minima(augmented,old.weights,targets)
            for full,(cost,row) in zip(new.lifts,fibers['solutions']):
                boundary=dot(list(map(abs,full[old.n:])),new.weights[old.n:])
                require(cost/q**2+boundary==1,'exact complete native block infimum at every new vertex')
            repair['augmented_vertex_fibers']=fibers
            (OUT/'transport_repair.json').write_text(json.dumps(repair,default=encode,indent=2)+'\n')
            print('REPAIR old-support minimum',restricted.opt['price'],'old winner residual',residual,
                  'zero-image correction cost',corr.norm(residual),'corrected old price',repair['repaired_price'],flush=True)
    bodies=[]
    for d in (3,4):
        body=polynomial_body(f'nonmonotone_{2*d}',9,8,3680888,(1,5,2),d,8)
        body.minimum();bodies.append(body);records.append(body.record())
        print(body.label,'min',body.opt['price'],'radial',body.radial,'image',body.opt['image'],flush=True)
    comparisons.append(compare(*bodies))
    (OUT/'transport.json').write_text(json.dumps(dict(bodies=records,comparisons=comparisons),default=encode,indent=2)+'\n')
    for c in comparisons:
        print('COMPARE',c['old'],c['new'],'min ratio',c['minimum_ratio'],'radial ratio',c['radial_ratio'],flush=True)
        for key in ('same_normalized_images','same_physical_pairs'):
            print(key,{k:float(v[0]) for k,v in c[key].items()},flush=True)

if __name__=='__main__':main()
