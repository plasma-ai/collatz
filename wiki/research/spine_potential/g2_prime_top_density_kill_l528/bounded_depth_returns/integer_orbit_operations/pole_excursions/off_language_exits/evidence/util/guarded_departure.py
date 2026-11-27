"""Actual paid G entries with a shallow off-language input and a deep output.

Also checks the finite terminal bank used to prove convergent completions
with an original mod-103 guard. Its discrete exponent construction is proved
in the retained proofs, rather than calculated at an enormous modulus.
"""
import json
from math import lcm
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
OUT = HERE / "output"
ASSETS = HERE / "assets"
from .arithmetic import trajectory
from .arithmetic import data, need, residue, step
from .arithmetic import prefix_word
from .half_phase import shadow, min_product
from .later_exits import full_trace

B = prefix_word()
U = "11110111000"
EI = "1100011111010101111111111011010101000101001110110001001010011110011000"
EO = "1000111101110001111011100011110111000111101110001111011100011110111000"
Q, O0, C0 = data(B)
P0 = F(3**O0,2**Q)
MU = F(2187,2048)
ALPHA = F(243,206)
GAMMA = F(9,206)*P0
R = F(-253,27)


def A(x):
    need((x+17)%206 == 0,"original A integrality")
    return -17+9*((x+17)//206)


def G(x):
    need((x+17)%206 == 0,"actual G integrality")
    return -17+243*((x+17)//206)


def terminal_bank():
    need(pow(2,51,103)==1 and pow(2,17,103)!=1 and pow(2,3,103)!=1,
         "exact order 51 modulo 103")
    rows=[]
    for a in range(1,928):
        if a%3==0:
            continue
        vals,odd,ds=full_trace(a)
        need(vals[-1]==1,"each terminal bank integer reaches one")
        rows.append(dict(a=a,steps=len(vals)-1,D=ds[0]))
    need(len(rows) == 618 and max(row['D'] for row in rows) <= 27,
         "complete terminal bank and uniform full envelope bound")
    return rows


def check_small_completion():
    # Execute the exponent argument, including source parity and mod-103,
    # on every word of length 1..7 ending in one. No randomness.
    rows=[]
    for L in range(1,8):
        for k in range(1<<(L-1)):
            w="".join(str((k>>i)&1) for i in range(L-1))+"1"
            _,O,C=data(w)
            for source_guard in (0,6,102):
                r=(pow(3,O,103)*source_guard+C)*pow(2,-L,103)%103
                b=C*pow(2,-L,9)%9
                a=next(a for a in range(1,928) if a%103==r and a%9==b)
                M=2*3**(O-1)
                target=C*pow(a*2**L,-1,3**O)%(3**O)
                j3=next(j for j in range(M) if pow(2,j,3**O)==target)
                need(O==1 or j3%6==0,"exponent compatible with mod 103")
                J=next(j3+h*M for h in range(51) if (j3+h*M)%51==0)
                J+=lcm(M,51)
                n=(a*2**(L+J)-C)//3**O
                need(n%103==source_guard,"same original odd-prime guard")
                x=n
                for e in w:
                    need(x%2==int(e),"literal prefix at constructed source")
                    x=step(x)
                need(x==a*2**J,"convergent terminal completion")
                rows.append(dict(word=w,guard=source_guard,a=a,J=J))
    return rows


def main():
    sh=shadow(R)
    need(sh["pre"]=="10110" and sh["cycle"]=="101", "exact off-language input shadow")
    need(-17+ALPHA*(R+17)==-8,"G maps shadow to -8")
    need(min_product(sh["pre"]+sh["cycle"])==F(81,128),"tail price minimum")
    pre=B+U*65+EI+U*12
    t=len(pre)
    s=t-Q
    need(P0*MU**77*F(3**40,2**70)*F(81,128)>1,
         "old original padding pays the new departure")
    rows=[]
    for r in (32,64,128,256):
        word=pre+sh["pre"]+sh["cycle"]*r+"11111"
        base,unit=residue(word),1<<len(word)
        lift=(6-base)*pow(unit,-1,103)%103
        if lift==0:
            lift=103
        n=base+lift*unit
        need(n%103==6 and min_product(word)>=1,"actual original guard and every prefix")
        xs,dx,xi=trajectory(n,[Q,t])
        m=A(xs[Q][0])
        need(0<m<n,"one originally paid smaller companion")
        ys,dy,yi=trajectory(m,[s,s+3,s+3*r+1])
        x,y=xs[t][0],ys[s][0]
        need(y==G(x),"literal original G entry")
        need(xs[t][2]==1 and dx[t]==3,"full input pd at off-language departure")
        need(dy[s]>=9*r,"arbitrarily deep off-language output")
        px=F(3**xs[t][1],2**t)
        py=F(3**ys[s][1],2**s)
        Kx=F(x+1)/px
        Ky=F(y+1)/py
        need(Ky==GAMMA*Kx+16*(ALPHA-1)/py,"complete original cost")
        need(Ky/Kx<F(1,10),"strict original 1/10 cap")
        expected_exit=s+3*r+1
        ey,eo,_=ys[expected_exit]
        Kexit=F((ey+1)*2**expected_exit,3**eo)
        need(Kexit==Ky+7/py,"three even deposits, then no odd-run cost")
        need(Kexit/Kx<F(1,10),"price remains paid at the depth-four candidate")
        full_y,full_o,full_D=full_trace(m)
        full_x,_,_=full_trace(n)
        def cycle_extend(values,j):
            if j<len(values):
                return values[j]
            return 1 if (j-(len(values)-1))%2==0 else 2
        stop=max(len(full_y),len(full_x)-Q)+2
        returns=[j for j in range(s+1,stop)
                 if 206*(cycle_extend(full_y,j)+17)
                 ==243*(cycle_extend(full_x,Q+j)+17)]
        need(not returns, "no later synchronous G return on this complete fixture")
        exit_row=None
        for e in range(s,len(full_y)):
            if full_D[e]>12:
                continue
            cost=F((full_y[e]+1)*2**e,3**full_o[e])
            if cost<=F(1,10)*Kx:
                exit_row=dict(time=e,delay=e-s,D=full_D[e],
                              output_bits=full_y[e].bit_length(),
                              price_ratio=str(cost/Kx),output=str(full_y[e]))
                break
        need(exit_row is not None,"this finite guarded fixture has a later full-depth exit")
        rows.append(dict(r=r,word=word,source=str(n),companion=str(m),
                         source_lift=lift,input_time=t,output_time=s,
                         input_D=dx[t],output_D=dy[s],input_info=xi,output_info=yi,
                         original_ratio=str(Ky/Kx),candidate_time=expected_exit,
                         candidate_D=dy[expected_exit],later_exit=exit_row,
                         later_synchronous_G_returns=returns))
    bank=terminal_bank()
    completions=check_small_completion()
    out=dict(shadow=sh,input_prefix=pre,output_prefix=U*65+EO+U*12,
             input_time=t,output_time=s,normalized_coefficient=str(GAMMA),
             fixtures=rows,terminal_bank=bank,small_completions=completions)
    (OUT / "guarded_departure.json").write_text(json.dumps(out,indent=2)+"\n")
    print(json.dumps(dict(normalized_coefficient=str(GAMMA),
                         terminal_bank_size=len(bank),small_completions=len(completions),
                         terminal_max_D=max(a["D"] for a in bank),
                         rows=[dict(r=a["r"],input_D=a["input_D"],output_D=a["output_D"],
                                    candidate_D=a["candidate_D"],
                                    later_G_returns=a["later_synchronous_G_returns"],
                                    later_exit={k:v for k,v in a["later_exit"].items()
                                                if k not in ("output","price_ratio")},
                                    later_ratio=float(F(a["later_exit"]["price_ratio"])))
                               for a in rows]),indent=2))


if __name__=="__main__":
    main()
