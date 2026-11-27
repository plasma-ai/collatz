"""Rectangular two-point contact: saturated coefficient lattice and exact LLL."""
from math import gcd,lcm,log2
from fractions import Fraction as Q
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
from .contact import word,data,primitive,evaluate,xgcd,gauss
from .words import val,check

def sat(vs):
 rank=len(vs);B=Matrix.eye(rank);index=1
 for col in zip(*vs):
  den=lcm(*(x.denominator for x in col))
  if den==1:continue
  row=Matrix([[int(x*den) for x in col]])*B
  change=Matrix.eye(rank)
  rr=list(map(int,row))
  for j in range(1,rank):
   a,b=rr[0],rr[j]
   if not b:continue
   g,u,v=xgcd(a,b)
   rot=Matrix.eye(rank);rot[0,0]=u;rot[j,0]=v;rot[0,j]=b//g;rot[j,j]=-a//g
   change=change*rot;rr=list(map(int,Matrix([rr])*rot))
  check(all(not x for x in rr[1:]),'unimodular row compression')
  g=abs(rr[0]);mul=den//gcd(den,g)
  if mul==1:continue
  for j in range(rank):change[j,0]*=mul
  index*=mul
  B=hermite_normal_form(B*change,D=index)
 out=[]
 for j in range(rank):
  v=[sum(vs[t][k]*int(B[t,j]) for t in range(rank)) for k in range(len(vs[0]))]
  check(all(x.denominator==1 for x in v),'full rectangular integral kernel')
  out.append(list(map(int,v)))
 return out

def space(f,i,H,p,q):
 d=f['depths'][i];fw=[Q(0)];bw=[]
 for j in range(1,p+1):
  k=f['N'][i+j-1]-f['N'][i];s=f['S'][i+j]-f['S'][i]
  fw.append(-Q(2)**(k-d*(j-1))*f['C'][i+j-1]*Q(3)**(d*j-s))
 for k in range(q+1):
  dm=f['S'][i]-f['S'][i-k];km=f['N'][i]-f['N'][i-k-1]
  bw.append(f['C'][i-k-1]*Q(3)**(dm-d*k)*Q(2)**(d*(k+1)-km))
 rows=[]
 for k in range(p):rows.append([fw[k-j] if j<=k else Q(0) for j in range(H+1)]+[Q(j==k) for j in range(H+1)])
 for k in range(H-q+1,H+1):rows.append([bw[j-k] if j>=k else Q(0) for j in range(H+1)]+[Q(j==k) for j in range(H+1)])
 eq=[primitive(r) for r in rows];ker=Matrix(eq).nullspace()
 vs=[[Q(int(x.p),int(x.q)) for x in v] for v in ker]
 basis=sat(vs)
 check(all(sum(x*y for x,y in zip(r,v))==0 for r in eq for v in basis),'complete rectangular contact equations')
 free=[]
 for j in range(len(vs)):
  free.append(next(k for k in range(len(vs[0])) if all(vs[t][k]==int(t==j) for t in range(len(vs)))))
 bound=abs(int(Matrix([[v[k] for k in free] for v in basis]).det()))
 check(bound>0,'nonzero maximal-minor bound for modular HNF')
 column_span=hermite_normal_form(Matrix(basis),D=bound)
 check(column_span==Matrix.eye(len(basis)),'independent saturated coefficient kernel')
 return basis,d,eq

def image_basis(vs, images):
    size=len(vs[0]); slope=0; first=[0]*size; intercept=0
    for v,(a,b) in zip(vs,images):
        g,u,w=xgcd(slope,a)
        first=[u*x+w*y for x,y in zip(first,v)]
        intercept=u*intercept+w*b;slope=g
    check(slope>0,'rank-two image has a nonzero slope')
    constant=0;second=[0]*size
    for v,(a,b) in zip(vs,images):
        z=[x-(a//slope)*y for x,y in zip(v,first)];c=b-(a//slope)*intercept
        g,u,w=xgcd(constant,c)
        second=[u*x+w*y for x,y in zip(second,z)];constant=g
    check(constant>0,'full image lattice has rank two')
    k=intercept//constant
    first=[x-k*y for x,y in zip(first,second)];intercept-=k*constant
    return [first,second],[[slope,intercept],[0,constant]]

def run(name,i,h,extra):
 H=h+extra
 ds,gaps=word(name,i+2*H+8);f=data(ds,gaps)
 vs,d,eq=space(f,i,H,h,h)
 # Exact integer LLL; no float controls any verdict.
 reduced,trans=Matrix(vs).lll_transform()
 check(trans*Matrix(vs)==reduced and abs(int(trans.det()))==1,'exact unimodular coefficient reduction')
 rows=[]
 for v0 in reduced.tolist():
  v=list(map(int,v0));check(all(sum(x*y for x,y in zip(r,v))==0 for r in eq),'reduced full contact equations')
  (a,b),g=evaluate(f,i,H,d,v)
  row=dict(coeff_bits=max(abs(x) for x in v).bit_length(),zero_image=g==0)
  if g:
   a//=g;b//=g;value=a*f['M']+b;norm=abs(a)+abs(b)
   z=val(value,2)
   integer_root=(a!=0 and (-b)%a==0 and -b//a>0)
   check(bool(value), 'selected coefficient row does not vanish at the fixture source')
   row.update(a_bits=abs(a).bit_length(),norm_bits=norm.bit_length(),value_zero=value==0,source_precision=z,positive_integer_root=integer_root,gain=None if not value else z-log2(norm),source_determined=bool(value) and (not a or z < f['N'][-1]+1+val(a,2)))
  rows.append(row)
 raw=[evaluate(f,i,H,d,list(map(int,v)))[0] for v in reduced.tolist()]
 rank=Matrix(raw).rank()
 ilift,ibasis=image_basis([list(map(int,v)) for v in reduced.tolist()],raw)
 check(all(evaluate(f,i,H,d,v)[0]==tuple(r) for v,r in zip(ilift,ibasis)), 'integer full-image lifts')
 global_content=gcd(*(x for r in ibasis for x in r))
 small=[[x//global_content for x in r] for r in ibasis]
 image_reduced,image_change=gauss(small)
 image_rows=[]
 for r,cs in zip(image_reduced,image_change):
  v=[sum(cs[j]*ilift[j][k] for j in range(2)) for k in range(len(vs[0]))]
  check(evaluate(f,i,H,d,v)[0]==tuple(global_content*x for x in r),'short image exact coefficient lift')
  c=gcd(*r);a,b=[x//c for x in r];value=a*f['M']+b;n=abs(a)+abs(b);z=val(value,2)
  check(bool(value), 'selected image row does not vanish at the fixture source')
  check(not a or z < f['N'][-1]+1+val(a,2),'short image precision fixed by the retained word')
  image_rows.append(dict(norm_bits=n.bit_length(),source_precision=z,gain=None if not value else z-log2(n),positive_integer_root=bool(a) and (-b)%a==0 and -b//a>0,lift_bits=max(abs(x) for x in v).bit_length()))
 index=abs(small[0][0]*small[1][1]);binary_index=val(index,2)
 odd_index=index//2**binary_index
 raw_minors=gcd(*(raw[j][0]*raw[k][1]-raw[k][0]*raw[j][1] for j in range(len(raw)) for k in range(j+1,len(raw))))
 check(raw_minors==abs(ibasis[0][0]*ibasis[1][1]),'full image index from every minor')
 zero_kernel_dimension=0
 if extra:
  prior,_,_=space(f,i,H-1,h,h)
  for v in prior:
   aa=[0]*(H+1);bb=[0]*(H+1)
   for j in range(H):
    aa[j]-=2**d*v[j];aa[j+1]+=3**d*v[j]
    bb[j]-=2**d*v[H+j];bb[j+1]+=3**d*v[H+j]
   z=aa+bb
   check(all(sum(x*y for x,y in zip(r,z))==0 for r in eq),'numerical-factor kernel contact')
   check(evaluate(f,i,H,d,z)[0]==(0,0),'numerical-factor kernel has zero image')
  zero_kernel_dimension=len(prior)
  check(zero_kernel_dimension==len(vs)-2,'entire rational zero-image dimension')
 e1=ibasis[0][0]*f['M']+ibasis[0][1];e2=ibasis[1][1];evg=gcd(e1,e2)
 rootlift=[(e2//evg)*x-(e1//evg)*y for x,y in zip(*ilift)]
 rootimage=evaluate(f,i,H,d,rootlift)[0];tt=ibasis[0][0]*ibasis[1][1]//evg
 check(rootimage==(tt,-tt*f['M']),'complete original-source root line lift')
 height=max(abs(x) for x in rootlift)
 check(4*height*2**d>=3**d-2**d,'small-coefficient positive-bank root guard control')
 out=dict(name=name,i=i,h=h,H=H,p=h,q=h,dimension=len(vs),image_rank=rank,rows=rows,image_rows=image_rows,binary_index=binary_index,odd_index_bits=odd_index.bit_length(),zero_kernel_dimension=zero_kernel_dimension,root_lift_bits=height.bit_length())
 return out
