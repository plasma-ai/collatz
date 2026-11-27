"""Stage and evaluation-lattice identities with compatible rational inputs;
also retain an explicit non-compatible Omega point."""
import sys,json
from pathlib import Path
from common import *
from flint import fmpq

def val2(x):
    x=fmpq(x);n=abs(int(x.numerator));d=int(x.denominator)
    if not n:return None
    return (n&-n).bit_length()-(d&-d).bit_length()

def run(k,a,eta):
    T=4**k-1;d=k+8;u=a**(d+1);z=fmpq(2**(d+4),u);w=2*z*z
    A=2**(2*d+9);B=u*u;Sig=(2*a+40)+(3*a+52)*z;Xi=(4-a)*z-16
    eps=M.signs(2*k);G=sum(e*w**i for i,e in enumerate(eps));NG=B**(T-1)*G
    require(NG.denominator==1, 'stage_rel_exact: NG.denominator == 1')
    source=eta*z*(Sig*(1-w**T)/(1-w)+Xi*G)/32
    # Start by specifying an integral terminal bank, and invert the full stage.
    Ysprime=fmpq(1);Ys=w**T*Ysprime-source
    q=int(Ys.denominator);require(q%2==1, 'stage_rel_exact: q % 2 == 1')
    Y=Ys
    for e in eps:
        for g in ((2,3) if e==1 else (3,2)):
            Y=(a**(d+1)*Y+eta*2**d*(a+4*(2**g-1)))/2**(d+g+2)
            require(Y.denominator%2==1, 'stage_rel_exact: Y.denominator % 2 == 1')
    require(Y==Ysprime, 'stage_rel_exact: Y == Ysprime')
    X0=q*B*B*eta*z*Xi*(1-w)
    Y0=q*(32*(B-A)*Ysprime+eta*B*z*Sig)
    Z0=-q*(32*(B-A)*Ys+eta*B*z*Sig)
    require(all(x.denominator==1 for x in (X0,Y0,Z0)), 'stage_rel_exact: all((x.denominator == 1 for x in (X0, Y0, Z0)))')
    require(X0*NG==A**T*Y0+B**T*Z0, 'stage_rel_exact: X0 * NG == A ** T * Y0 + B ** T * Z0')
    # An arbitrary primitive Omega point need not induce integral stage ends.
    xx=A**T;yy=NG;zz=0
    require(xx*NG==A**T*yy+B**T*zz, 'stage_rel_exact: xx * NG == A ** T * yy + B ** T * zz')
    induced_end=(B*eta*z*Xi*yy/xx-eta*z*Sig/(1-w))/32
    induced_start=-(B*eta*z*Xi*zz/xx+eta*z*Sig/(1-w))/32
    require(induced_start+source==w**T*induced_end, 'stage_rel_exact: induced_start + source == w ** T * induced_end')
    require(val2(induced_end)<0, 'stage_rel_exact: val2(induced_end) < 0')
    print(json.dumps({'k':k,'a':a,'eta':eta,'compatible_stage_integral':True,'signed_omega_identity':True,
      'arbitrary_omega_end_v2':val2(induced_end),'arbitrary_omega_point_is_box_point':False}),flush=True)
if __name__=='__main__':
    for k in (3,4):
        for a,eta in ((3,1),(3,-1),(5,1)):run(k,a,eta)
