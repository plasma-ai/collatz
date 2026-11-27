"""Exact first test of a least-source defect, retaining the entire carry.

This checks identities and finite cases only. D>=0 for every live native
word is an open stronger supplier. The relaxed endpoint example is not a
Collatz orbit and is used only to refute a summary-state induction.
"""

from fractions import Fraction as Q
from itertools import product
from pathlib import Path

from .records import CASES, need


ROOT=Path(__file__).resolve().parent

# Finite test source selection from Barina's path-record page,
# https://pcbarina.fit.vut.cz/path-records.htm, read 2026-10-28.
# Only the starting integers are consumed. Every orbit below is recomputed.
RECORD_SOURCES=[27,319804831,1410123943,3716509988199,9016346070511,
                1254251874774375,10709980568908647,1980976057694848447]


def block(word):
    P,E,D=1,0,1
    for eps in word:
        if eps:
            P*=3
            E*=3
        else:
            E+=D
        D*=2
    # Source y=x+1 is -E/P modulo 16; x=y-1.
    y=(-E*pow(P,-1,D))%D
    r=(y-1)%D
    x=r
    for eps in word:
        need(x%2==eps,(word,r,"parity cylinder"))
        x=(3*x+1)//2 if eps else x//2
    return dict(word="".join(map(str,word)),A=P,C=E,residue=r,
                coefficient_spending=(P>16))


def source(m,H):
    x,P,E,Qn=m,1,0,1
    rows=[]
    alive=True
    for u in range(H+1):
        r=m%Qn
        y0=(P*(r+1)+E)//Qn
        need(P*(r+1)+E==Qn*y0,(m,u,"least source admission"))
        need(Qn*(x+1)==P*(m+1)+E,(m,u,"original source admission"))
        defect=(u+1)*Qn*(r+1)-P
        original=(u+1)*Qn*(m+1)-P
        alive=alive and P>=Qn
        if alive:
            need(defect>=0,(m,u,"finite least-source supplier test"))
        rows.append(dict(u=u,x=x,P=P,Q=Qn,E=E,r=r,y0=y0,D=defect,
                         D_original=original,live=alive,eps=x%2))
        if u==H:
            break
        eps=x%2
        delta=(m//Qn)%2
        # Adding Q to a source changes its current endpoint by odd P.
        need(eps==((y0-1+P*delta)%2),(m,u,"exact lift bit"))
        A=3 if eps else 1
        rnew=r+Qn*delta
        want=A*defect+((2-A)*u+4-A)*(r+1)*Qn+2*(u+2)*Qn**2*delta
        Pnew=A*P
        Qnew=2*Qn
        need(want==(u+2)*Qnew*(rnew+1)-Pnew,(m,u,"one-step defect"))
        E=3*E if eps else E+Qn
        P,Qn=Pnew,Qnew
        x=(3*x+1)//2 if eps else x//2
    for u in range(0,H-3,4):
        old,new=rows[u],rows[u+4]
        word=[row["eps"] for row in rows[u:u+4]]
        b=block(word)
        A,C=b["A"],b["C"]
        delta=(new["r"]-old["r"])//old["Q"]
        need(0<=delta<16,(m,u,"four source bits"))
        need(new["E"]==A*old["E"]+old["Q"]*C,(m,u,"full four-step carry"))
        rhs=(A*old["D"]+(16*(u+5)-A*(u+1))*(old["r"]+1)*old["Q"]
             +16*(u+5)*old["Q"]**2*delta)
        need(rhs==new["D"],(m,u,"four-step defect"))
        if delta>0:
            need(new["D"]>0,(m,u,"new source bit pays this block"))
    return dict(m=m,H=H,live_points=sum(r["live"] for r in rows),
                least_defect=min(r["D"] for r in rows if r["live"]),
                source_stabilizes_at=m.bit_length())


def relaxed_failure():
    # All data below satisfy endpoint integrality, positive shifted carry,
    # 1 <= lambda <= (m+1)(u+1), and a valid native odd next step.
    # They do not encode a literal 16-step orbit of m=1.
    m,u,o,x=1,16,13,49
    P,Qn=3**o,2**u
    E=Qn*(x+1)-P*(m+1)
    D=(u+1)*(m+1)*Qn-P
    need(E>0 and D>0 and P>=Qn and x%2==1,"relaxed admitted summary")
    xp=(3*x+1)//2
    Pp,Qp,Ep=3*P,2*Qn,3*E
    Dp=(u+2)*(m+1)*Qp-Pp
    need(Qp*(xp+1)==Pp*(m+1)+Ep and Dp<0,"summary cone fails")
    return dict(m=m,u=u,o=o,x=x,P=P,Q=Qn,E=E,D=D,
                next_x=xp,next_D=Dp,scope="not a native prefix of source 1")
