"""Literal replays for the new u production and the hybrid guard repair."""
import json
from fractions import Fraction as F
from pathlib import Path
from coupled_runs import affine,step


def require(ok,why):
    if not ok:
        raise ValueError(why)


def inverse(x,word):
    for c in word:
        if c=='P': y=4*x+2
        elif c=='U':
            require(x%3==0,('U',x))
            y=4*x//3
        else:
            require(x%3==2,('V',x))
            y=(2*x-1)//3
        require(y>=0 and step(y)[0]==x,'inverse edge')
        x=y
    return x


def q_guard(word,t,ternary=None):
    a,b,c=affine(word)
    modulus=2**b
    q=((2-c*pow(3,-a,modulus))*pow(9,-t,modulus))%modulus
    if ternary is not None:
        residue=(ternary+3)*pow(8,-t,81)%81
        q+=modulus*((residue-q)*pow(modulus,-1,81)%81)
    return q or (81*modulus if ternary is not None else modulus)


def forward_word(x,word):
    for c in word:
        x,actual=step(x)
        require(actual==c,('binary guard',c,actual))
    return x


def main():
    B='uoppoopuooop'
    D='uoouooouppou'
    ab,bb,cb=affine(B)
    ad,bd,cd=affine(D)
    require((ab,bb)==(8,18) and (ad,bd)==(10,18) and cb==cd,'symbolic constants')
    rows=[]
    for H in range(2,65):
        G='up'+'o'*(H-2)+D
        head=''.join({'o':'V','u':'U','p':'P'}[c] for c in G[::-1])
        w='p'+'o'*H+B
        aw,bw,cw=affine(w)
        ag,bg,cg=affine(G)
        require(F(cw-2*3**aw,2**bw)==F(cg-2*3**ag,2**bg),'shadow identity')
        for t in (1,2,5,16):
            q=q_guard(w,t)
            n=q*8**t-3
            X=forward_word(n,'ou'*t)
            require(X==q*9**t-3,'packet')
            y=forward_word(X,w)
            W=head+'UV'*(t-1)
            m=inverse(y,W)
            require(m==3*q*8**(t-1)-3 and 0<=m<n,'3/8 endpoint')
            z=m
            for _ in W: z=step(z)[0]
            require(z==y,'u meeting')
            rows.append(dict(H=H,t=t,q=str(q),n=str(n),m=str(m)))
    delayed=[]
    for H in range(2,17):
        G='up'+'o'*(H-2)+D
        head=''.join({'o':'V','u':'U','p':'P'}[c] for c in G[::-1])
        w='p'+'o'*H+B
        for t in (1,4):
            q=q_guard(w,t,45)
            x=q*8**t-3
            N=(64*x-45)//81
            require(81*N==64*x-45 and forward_word(N,'oouu')==x,'delayed stem')
            y=forward_word(forward_word(x,'ou'*t),w)
            m=inverse(y,head+'UV'*(t-1))
            require(0<=m<N,'delayed unchanged original')
            delayed.append(dict(H=H,t=t,N=str(N),m=str(m)))
    counter=json.loads((Path(__file__).resolve().parents[1] / 'assets' / 'reset_counterexample.json').read_text())
    hybrid=[]
    for H in (260,1000):
        w='p'+'o'*H+counter['B']
        for t in (1,8,16):
            q=q_guard(w,t,70)
            n=q*8**t-3
            X=forward_word(n,'ou'*t)
            forward_word(X,w)
            W='UV'*(t-1)+'PVVUVVV'
            m=inverse(X,W)
            require(81*m==64*n-25 and 0<=m<n,'hybrid original capture')
            z=m
            for _ in W: z=step(z)[0]
            require(z==X,'hybrid meeting')
            hybrid.append(dict(H=H,t=t,q=str(q),n=str(n),m=str(m),n_mod_81=n%81))
    out=dict(B=B,D=D,offset=cb,packet_count=len(rows),delayed_count=len(delayed),
             hybrid_count=len(hybrid),packet=rows,delayed=delayed,hybrid=hybrid)
    (Path(__file__).resolve().parents[1] / 'output' / 'press_replay.json').write_text(json.dumps(out,indent=2)+'\n')
    print('passed',len(rows),'u productions',len(delayed),'delayed',len(hybrid),'hybrid','offset',cb)


if __name__=='__main__':
    main()
