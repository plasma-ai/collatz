"""Ordinary long-future cylinders with arbitrarily long short pasts.

The integers are retained by exact power expressions.  Enormous ordinary
integers need not be allocated to certify their residues and real guards.
This does not reach the original past cost K_b, which is linear in b.
"""
from pathlib import Path
import json
import os

from crt_geometry import need, state, val

HERE = Path(os.environ["P5_ZERO_FIBRE_OUTPUT"])
WORD = (3,3,2,2,2,3,3,3)
J,K,E = state(tuple(reversed(WORD)))
D = 3**K-2**J
BASE = 206886632
COEFF = (D*BASE+E)//2**J
PERIOD = 4*(D-1)


def v3(x):
    n=0
    while x and x%3==0:
        x//=3
        n+=1
    return n


def setup_checks():
    need((J,K,E,D,COEFF,PERIOD)==
         (29,21,10795576264,9923482291,3824077248,39693929160),
         "retained exact parameters")
    need(D*BASE+E==COEFF*2**J and 0<COEFF<D,"finite growing periodic lift")
    z=BASE
    for d in WORD:
        need(val(z)==d,"baseline literal periodic block")
        z=(3**d*z+2**d)//2**(d+1)
    need(z==4030963880 and val(z)==3,"baseline full terminal depth")
    need(pow(2,J*PERIOD,D)==1,"explicit modulus-D period; no primality theorem assumed")
    need(PERIOD%4==0 and v3(PERIOD)==1 and J%3,"period and elementary 3-adic lift order")
    need(v3(COEFF)==v3(E-4*D)==2 and v3(BASE+4)==4,"unit factors for the simultaneous past lift")
    # For every n>=1, the normalized size lies between its n=1 value
    # and its positive limit.  These exact rational inequalities put all
    # later points in the same starred band, b=Jn-2.
    need(16*BASE>=17*2**(J-2),"baseline lower starred band guard")
    need(64*COEFF<31*D,"limiting upper starred band guard")
    return dict(word=WORD,J=J,K=K,E=E,D=D,coefficient=COEFF,period=PERIOD,
                base=BASE,base_terminal=z,
                expression="a(n)=(3824077248*2^(29*n)-10795576264)/9923482291",
                band_expression="b(n)=29*n-2")


def lift(r):
    need(r>=2,"the lifting subgroup starts modulo nine")
    precision=2*r-1
    c=COEFF//9
    target=(E-4*D)//9
    modulus=3**precision
    unit=target*pow(c*pow(2,J,modulus),-1,modulus)%modulus
    need(unit%9==1,"target belongs to 1+9 Z_3")
    t=0
    digits=[]
    # At each stage, 2^(J*PERIOD*3^(j-2)) has exact 3-adic
    # displacement j.  This is the elementary binomial lifting proof.
    for j in range(2,precision):
        m=3**(j+1)
        step=3**(j-2)
        displacement=(pow(2,J*PERIOD*step,m)-1)%m
        need(displacement%3**j==0 and displacement!=0,"each lift has one free ternary digit")
        candidates=[t+a*step for a in range(3)
                    if pow(2,J*PERIOD*(t+a*step),m)==unit%m]
        need(len(candidates)==1,"unique exact lifted exponent digit")
        next_t=candidates[0]
        digits.append((next_t-t)//step)
        t=next_t
    lift_period=3**(precision-2)
    need(0<=t<lift_period,"least lifted exponent representative")
    # Add one whole exponent period.  This gives n>r and makes positivity
    # of every ordinary inverse block immediate, without large integers.
    n=1+PERIOD*(t+lift_period)
    b=J*n-2
    need(n%PERIOD==1 and n>r,"same forward phase and adequate real history")
    need((COEFF*pow(2,J*n,D)-E)%D==0,"ordinary integer, not just a formal word")
    need((COEFF*pow(2,J*n,3**(2*r+1))+4*D-E)%3**(2*r+1)==0,
         "ordinary integer satisfies a(n)+4=0 mod 3^(2r+1)")
    terminal_residue=(COEFF*pow(3,K*n,16)-E)*pow(D,-1,16)%16
    source_residue=(-E)*pow(D,-1,16)%16
    need(source_residue==terminal_residue==8,"both original source and future terminal depth three")
    need(J*n-(WORD[-1]+1)<b+1<=J*n,"original first-crossing future cut")
    need(b-r>=3,"every inverse two stays positive: z_i>=2^(b-r)-4>=4")
    need(J*PERIOD*3**(2*r-3)<b<2*J*PERIOD*3**(2*r-3)+J,
         "band label is comparable to 3^(2r)")
    # A small independent binary-cylinder check of the periodic fixed point:
    # the general proof then repeats the same exactly checked affine block.
    bits=min(J*n,512)
    source_low=(-E*pow(D,-1,2**bits))%2**bits
    need((D*source_low+E)%2**bits==0,"periodic seed congruence is exact at checked binary precision")
    # Parse the actual canonical recent past with a finite exact ternary
    # residue.  This identifies where these particular examples stop, so
    # they cannot be mistaken for hits of the original long-past window.
    precision_left=2*r+256
    m=3**precision_left
    current=(COEFF*pow(2,J*n,m)-E)*pow(D,-1,m)%m
    past=[]
    while precision_left>=4:
        if (2*current-1)%9:
            break
        d=3 if (2*current-1)%27==0 else 2
        current=2**d*((2*current-1)//3**d)
        precision_left-=d
        current%=3**precision_left
        past.append(d)
    need(precision_left>=4 and (2*current-1)%9!=0,"certified actual past failure before residue precision runs out")
    need(tuple(past[:r])==(2,)*r,"all prescribed recent inverse twos are literal")
    need(b-len(past)>=3,"all represented inverse endpoints are positive")
    need(2*sum(past)<b,"the failed past is much shorter than original K_b")
    return dict(r=r,exponent=n,band=b,lift_residue=t,lift_period=lift_period,
                lifting_digits=digits,source_residue_mod16=source_residue,
                terminal_residue_mod16=terminal_residue,
                source_plus_four_divisible_by=3**(2*r+1),
                oldest_expression=f"8^{r}*(a(n)+4)/9^{r}-4",
                oldest_residue_mod3=2,
                complete_canonical_recent_past=past,past_odd_cost=sum(past),
                next_inverse_numerator_mod9=(2*current-1)%9,
                represented_integer_bits_at_most=J*n,
                materialized_large_integer=False)


def main():
    parameters=setup_checks()
    rows=[lift(r) for r in (2,3,4,5,8,12,32,64)]
    result=dict(parameters=parameters,families=rows,
                standing="Exact ordinary families for the full future cut and logarithmic past cuts; not for K_b.")
    (HERE/"finite_prefix_family_result.json").write_text(json.dumps(result,indent=2)+"\n")
    for row in rows:
        print(json.dumps({key:row[key] for key in ("r","exponent","band","lift_period")}),flush=True)


if __name__=="__main__":
    main()
