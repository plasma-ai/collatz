"""Matched affine image sections for certified actual content divisors."""
from fractions import Fraction as F
import sys
import gmpy2 as gp
from shared import MATCHED
from borrowed_cuts import need
sys.path.insert(0,str(MATCHED))
from util.images import image_modulus

def image_section(match,inc,gs,path,M,Y):
    lat=image_modulus((F(2),F(1)),match,inc,gs)
    if lat['inconsistent']:
        return dict(kind='empty_endpoint')
    p,t,c=path
    bx,by=lat['base'];a,b,d,e=lat['matrix']
    u,v=-p*a+t*d,-p*b+t*e
    rhs=c+p*bx-t*by
    h,ss,zz=map(int,gp.gcdext(u,v))
    if rhs%h:
        return dict(kind='empty_path')
    n=rhs//h
    x0,y0=bx+(a*ss+b*zz)*n,by+(d*ss+e*zz)*n
    dx,dy=(a*v-b*u)//h,(d*v-e*u)//h
    if dx<0:dx,dy=-dx,-dy
    sh=x0//dx;x0-=sh*dx;y0-=sh*dy
    aa,bb,cc=map(F,lat['form'])
    h0,dh=aa*x0+bb*y0+cc,aa*dx+bb*dy
    need(h0.denominator==dh.denominator==1,'integral image')
    h0,dh=int(h0),int(dh)
    residue=h0%abs(dh) if dh else h0
    gap=(min(residue,abs(dh)-residue) if residue else abs(dh)) if dh else abs(h0)
    H=aa*M+bb*Y+cc
    need(-p*x0+t*y0==c and -p*dx+t*dy==0,'complete path line')
    return dict(kind='line',base=[x0,y0],direction=[dx,dy],image=[h0,dh],
                gap=gap,zero_allowed=residue==0,H=str(H),
                strict=abs(H)<gap and (H!=0 or residue!=0))
