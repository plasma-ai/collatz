"""Exact symbolic positive-integer closure; no enormous power is expanded."""
from common import check

def run(D):
    k=2*D+8
    word=[1,0]+[1]*k+[0,1,0]+[1]*D+[0]+[1]*(D+1)+[0,1]
    T=len(word)
    O,v=0,0
    for t,b in enumerate(word):
        if b:
            O+=1
            v*=3
        else:
            v+=2**t
    check(T==k+2*D+9 and O==k+2*D+4 and v%3==0,'whole closing prefix')
    modulus=3**O
    target=(v*pow(2**T,-1,modulus)-1)%modulus
    check(target%3==2,'odd closing exponent exists')
    G=1
    for n in range(1,O):
        period=2*3**(n-1)
        modnext=3**(n+1)
        choices=[G+j*period for j in range(3)
                 if pow(2,G+j*period,modnext)==target%modnext]
        check(len(choices)==1,'unique three-adic exponent lift')
        G=choices[0]
    period=2*3**(O-1)
    if G<=v.bit_length()+T+10:
        G+=period*((v.bit_length()+T+10-G)//period+1)
    check(G%2==1 and G>v.bit_length()+T+10,'positive large integer seed bound')
    check((2**T*(pow(2,G,modulus)+1)-v)%modulus==0,'seed integrality without expansion')
    # Replay the complete initial prefix using its exact dyadic residue.
    # This certifies the prefix of the symbolic bank, not equality of this
    # small representative to the enormous closing seed.
    dyadic=2**(T+1)
    residue=(2**T*(pow(2,G,dyadic)+1)-v)*pow(3**O,-1,dyadic)%dyadic
    R=residue+dyadic
    for b in word+[0]:
        check(b==(R%2==0),'symbolic bank full-prefix parity')
        R=3*R//2 if b else (R+1)//2
    # After the prefix the EXACT symbolic chart is 2^G+1. Thus x=2^G,
    # and precisely G even steps lead to x=1. Only the witness, endpoint
    # depth-one anchor and terminal depth-one cycle follow the old anchor.
    t_old=k+5
    later=[(k+D+6,D+1),(k+2*D+8,1),(T+G,1)]
    check(all(3*d-2*t<3*D-2*t_old for t,d in later),'old anchor is present-dominated')
    return dict(D=D,k=k,T=T,O=O,v=str(v),G=str(G),
                seed_expression='(2^T*(2^G+1)-v)/3^O - 1',
                old_anchor=t_old,witness=k+D+6,endpoint=k+2*D+8)
