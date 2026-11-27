"""Exact cyclic quotient construction; all tests are author diagnostics.

The correction preserves the complete sum/difference denominators, not just
their coarse gcds. Every correction has its sign and every grid phase is
reconstructed. No uniform exclusion is asserted by this script.
"""
from fractions import Fraction as F
from math import gcd, lcm
from pathlib import Path
import json
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p/'pyproject.toml').is_file())
BASE = ROOT / 'wiki/research/g0_cycles/global_large_reversal_returns/evidence/util'
sys.path.insert(0, str(BASE))
from words import rho
from terminal import family


def need(ok, label):
    if not ok:
        raise ArithmeticError(label)


def residue(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def closed_plane(Ns, qs, offsets, signs):
    a, b = F(1), F(0)
    for N, q, off, sign in zip(Ns, qs, offsets, signs):
        a, b = sign*N*a/q, (sign*N*b+off)/q
    x = b/(1-a)
    vals = []
    for N, q, off, sign in zip(Ns, qs, offsets, signs):
        vals.append(x)
        x = (sign*N*x+off)/q
    need(x == vals[0], 'closed plane')
    return vals


def quotient(vals, Ns, qs, offsets, signs, modulus):
    # Representatives are cyclic, determined by the entire source. They are
    # NOT independent local reference choices. Their values are in [0, modulus).
    e = [residue(x, modulus) for x in vals]
    z = [(x-y)/modulus for x, y in zip(vals, e)]
    corr = []
    for i, (N, q, off, sign) in enumerate(zip(Ns, qs, offsets, signs)):
        j = (i+1) % len(vals)
        c = off + sign*N*e[i] - q*e[j]
        need(c % modulus == 0, 'integral cyclic correction')
        c //= modulus
        corr.append(c)
        need(q*z[j] == sign*N*z[i]+c, 'corrected recurrence')
        need(z[i].denominator == vals[i].denominator,
             'complete denominator preserved')
    return e, z, corr


def pattern(H, words, forcing=1, label='', modulus=None):
    B, r = 1 << H, len(words)
    need(r % 2 == 1, 'odd reversals')
    need(all(w[-1] > H for w in words), 'legal reversals')
    Ns = [3**len(w) for w in words]
    qs = [1 << sum(w) for w in words]
    Rs = [rho(w) for w in words]
    S = closed_plane(Ns, qs, [forcing*(B+1)*R for R in Rs], [1]*r)
    W = closed_plane(Ns, qs, [forcing*(B-1)*R for R in Rs], [-1]*r)
    if modulus is None:
        modulus = (1 << (H+2)) * 3**min(9, min(map(len, words)))
    need(modulus % (4*B) == 0, 'ordinary grid modulus')
    ep, zp, cp = quotient(S, Ns, qs, [forcing*(B+1)*R for R in Rs], [1]*r, modulus)
    em, zm, cm = quotient(W, Ns, qs, [forcing*(B-1)*R for R in Rs], [-1]*r, modulus)
    full_den = None
    min_phase = None
    for i, word in enumerate(words):
        need((ep[i]+em[i]) % 4 == 2, 'large odd grid')
        need((ep[i]-em[i]) % (4*B) == 2*B, 'small odd grid')
        ell, sig = (S[i]+W[i])/2, (S[i]-W[i])/(2*B)
        need(0 < sig < ell < B*B*sig, 'positive cone')
        for x in (ell, sig):
            full_den = x.denominator if full_den is None else full_den
            need(x.denominator == full_den, 'common ordinary denominator')
        need(full_den == S[i].denominator*W[i].denominator, 'both conductors')
        need(ell == F(ep[i]+em[i],2)+F(modulus,2)*(zp[i]+zm[i]), 'large quotient lift')
        need(sig == F(ep[i]-em[i],2*B)+F(modulus,2*B)*(zp[i]-zm[i]), 'small quotient lift')
        # Literal inverse grid and all actual phases, with original rank word
        # retained in the output input. This is not a primitivity assertion.
        for pos, alpha in enumerate(word):
            min_phase = min(ell, sig) if min_phase is None else min(min_phase, ell, sig)
            rev = pos == len(word)-1
            ae, ass = (alpha+H, alpha-H) if rev else (alpha,alpha)
            ell, sig = (3*ell+forcing)/(1<<ae), (3*sig+forcing)/(1<<ass)
            if rev:
                ell, sig = sig, ell
            need(ell.denominator == full_den and sig.denominator == full_den, 'interior denominators')
            need(ell.numerator % 2 and sig.numerator % 2, 'exact interior valuation')
        j = (i+1) % r
        need(ell == (S[j]+W[j])/2 and sig == (S[j]-W[j])/(2*B), 'block reconstruction')
    t, a = sum(map(len,words)), sum(map(sum,words))
    D, M = (1<<a)-3**t, (1<<a)+3**t
    gD, gM = gcd(D,B+1), gcd(M,B-1)
    qD, qM = D//gD, M//gM
    # Recover each actual unit directly; compare full Q denominator.
    units = []
    Q = qD*qM
    for i, (sv,wv) in enumerate(zip(S,W)):
        ell, sig = (sv+wv)/2, (sv-wv)/(2*B)
        unit = (ell-sig)*gD*gM/((B*B-1)*(1<<(sum(words[i])-H)))
        need((unit*Q/forcing).denominator == 1, 'integer positive kernel')
        need(unit.denominator == full_den, 'full unit denominator')
        units.append(unit)
    return dict(label=label,H=H,forcing=forcing,t=t,a=a,r=r,words=words,
                modulus=modulus,gD=gD,gM=gM,
                actual_difference_divides_height=(W[0]/(forcing*(B-1))).denominator <= B-1
                    and (B-1) % (W[0]/(forcing*(B-1))).denominator == 0,
                den_S_bits=S[0].denominator.bit_length(),den_W_bits=W[0].denominator.bit_length(),
                full_den_bits=full_den.bit_length(),min_phase_floor=min_phase.numerator//min_phase.denominator,
                min_v=str(min(units)), ordinary=(full_den==1),
                residue_plus=ep,residue_minus=em,correction_plus=cp,correction_minus=cm,
                quotient_plus=[str(x) for x in zp],quotient_minus=[str(x) for x in zm],
                signed_counts={sgn:sum((x>0)-(x<0)==v for x in cp+cm)
                               for sgn,v in [('negative',-1),('zero',0),('positive',1)]},
                sum_residue_obstruction=sum(0<sv<e for sv,e in zip(S,ep)),
                difference_residue_obstruction=sum(abs(wv)<modulus and wv!=e and wv!=e-modulus
                                                  for wv,e in zip(W,em)))


def h31_modular():
    # Held long-return premise: one block R=(2^a+3^t)/(2^31-1), W=1.
    # Its long orbit is not rerun or independently verified by this check.
    H,t,a = 31,11545611,23091106
    B,c = 1<<H,(1<<H)-1
    L = 4*B*3**9
    q,N = pow(2,a,L*c),pow(3,t,L*c)
    need((q+N)%c==0, 'held H31 numerator divisibility')
    R = ((q+N)//c)%L
    Dm,Mm = (pow(2,a,L)-pow(3,t,L))%L,(pow(2,a,L)+pow(3,t,L))%L
    es = (B+1)*R*pow(Dm,-1,L)%L
    ew = c*R*pow(Mm,-1,L)%L
    need(ew==1 and es>2, 'H31 passes difference residue and fails small sum')
    need(gcd(pow(2,a,B+1)-pow(3,t,B+1),B+1)==1, 'H31 fails the residual sum guard')
    need((es+ew)%4==2 and (es-ew)%(4*B)==2*B, 'H31 propagated grid')
    # N/q<2^-100 follows from 3^3<2^5 and a>5t/3+100.
    need(t%3==0 and 27<32 and a>5*(t//3)+100, 'H31 exact ratio bound')
    # S=(B+1)/(B-1)*(1+N/q)/(1-N/q), hence 1<S<2.
    need((B+1)*((1<<100)+1)<2*c*((1<<100)-1), 'H31 sum upper bound')
    return dict(H=H,t=t,a=a,modulus=L,residue_S=es,residue_W=ew,
                sum_interval='1<S<2',difference_integral=True,sum_integral=False,
                scope='Modular consequence of held complete difference return; no orbit replay')


def main():
    rows=[]
    H,n,m=5,20,33
    ps=[]
    for j in (n//3,n//3+1):
        p=[1]*(n-1);p[j]=2;ps.append(p)
    w0=ps[0]+[m-sum(ps[0])]
    w1=ps[1]+[m+1-sum(ps[1])]
    R0,R1=rho(w0),rho(w1)
    delta=R0-R1;N=3**n;q=1<<m
    det=(q-N)*R1-(2*q-N)*R0
    need(det== -32033351194221002624 and det%delta==47128960,'unequal compensation fixture')
    # Keep the exact determinant's 2,3-smooth modulus, enlarged only for grid.
    L=lcm(delta,4*(1<<H))
    rows.append(pattern(H,[w0,w1,w0],label='H5 unequal denominators',modulus=L))
    # Fresh order test: same multiset, cyclically inequivalent arrangements.
    rows.append(pattern(H,[w0,w1,w0,w1,w0],label='H5 alternating five',modulus=L))
    rows.append(pattern(H,[w0,w0,w0,w1,w1],label='H5 grouped five',modulus=L))
    need(rows[-1]['residue_plus'] != rows[-2]['residue_plus'],'order-sensitive correction')
    rows.append(pattern(37,family(37,41),label='H37 anchor/terminal fixture'))
    rows.append(pattern(1,[[1,3]],label='d5 outside height divisor'))
    # The actual d31 closed walk A^139 Q^99, cut just after a reversal.
    AA=[(e,False) for e in (1,1,1,1,1,4)]
    ex=(1,1,1,1,1,4,2,2,3,3,1,1,2,1,1,2,1,1,1,2,2)
    QQ=[(e,i in (5,8,15)) for i,e in enumerate(ex)]
    letters=AA*139+QQ*99
    cut=next(i+1 for i,x in enumerate(letters) if x[1])
    letters=letters[cut:]+letters[:cut]
    blocks=[];cur=[]
    for e,rev in letters:
        cur.append(e)
        if rev:
            blocks.append(cur);cur=[]
    need(not cur,'d31 cut')
    rows.append(pattern(1,blocks,label='d31 mixed gains outside height divisor'))
    # Independent inhabited integer control with unequal blocks.
    source=json.loads((Path(__file__).resolve().parents[1]/'assets/forcing_controls.json').read_text())
    tested=0
    for row in source['examples']:
        f,H,word=row['f'],row['H'],row['word']
        t=len(word)//2
        beta=[(word[i]+word[i+t])//2 for i in range(t)]
        rev={i for i in range(t) if word[i]!=word[i+t]}
        cut=(max(rev)+1)%t
        seq=[(beta[(i+cut)%t],(i+cut)%t in rev) for i in range(t)]
        bs=[];cur=[]
        for e,rr in seq:
            cur.append(e)
            if rr:bs.append(cur);cur=[]
        need(not cur,'control cut')
        z=pattern(H,bs,f,label='inhabited forcing '+str(f))
        need(z['ordinary'],'changed-forcing ordinary control preserved')
        need(not z['actual_difference_divides_height'], 'rescaled control is outside the forcing-one actual-height domain')
        tested+=1
        if tested<=3 or len(bs)>1: rows.append(z)
    out=dict(rows=rows,unequal_remainder=dict(delta=delta,determinant=det,remainder=det%delta),
             H31=h31_modular(),integer_controls=tested,
             scope='Cyclic correction identities and exact fixtures; no uniform bound')
    alignment=[]
    for row in rows:
        B=1<<row['H']
        defects=[(B-1)*a-(B+1)*b for a,b in zip(row['correction_plus'],row['correction_minus'])]
        alignment.append(dict(label=row['label'],bad_blocks=sum(x!=0 for x in defects),
                              blocks=row['r'],first_defect=defects[0]))
    need(alignment[0]['first_defect']==205124433896,'first quotient alignment failure')
    need(2**69>7*3**9,'H42 positive corrected sum kernels at the proposed modulus')
    need(rows[0]['sum_residue_obstruction']==3, 'H5 three sum obstructions')
    need(rows[3]['r']==41 and rows[3]['t']==4591 and rows[3]['a']==7277, 'H37 exact input')
    need(rows[3]['min_phase_floor']==48 and rows[3]['sum_residue_obstruction']==41, 'H37 real and residue bounds')
    need(rows[3]['den_S_bits']==7276 and rows[3]['den_W_bits']==7278, 'H37 actual plane denominators')
    need(rows[3]['signed_counts']=={'negative':63,'zero':0,'positive':19}, 'H37 signed corrections')
    need(F(rows[4]['quotient_minus'][0]).denominator==5 and not rows[4]['actual_difference_divides_height'], 'd5 scope')
    need(F(rows[5]['quotient_minus'][0]).denominator==31 and not rows[5]['actual_difference_divides_height'], 'd31 scope')
    need(rows[5]['r']==297 and rows[5]['t']==2913 and rows[5]['a']==4617, 'd31 exact input')
    need(rows[5]['min_phase_floor']==1311 and rows[5]['sum_residue_obstruction']==0, 'd31 no sum rejection at this modulus')
    need(out['H31']['residue_S']==51896089837569 and out['H31']['residue_W']==1, 'H31 exact residue')
    out['alignment']=alignment
    out['H42_sum_over_modulus_lower_bound']=[2**69,7*3**9]
    controls=[(3,-1,[5,7]),(3,-1,[17,25,37,55,41,61,91]),
              (5,1,[13,33,83]),(5,1,[17,43,27]),(3,1,[-1]),
              (3,1,[-5,-7]),(3,1,[-17,-25,-37,-55,-41,-61,-91])]
    literal=[]
    for mult,f,cyc in controls:
        es=[]
        for j,x in enumerate(cyc):
            y=mult*x+f
            e=(abs(y)&-abs(y)).bit_length()-1
            need(y//(1<<e)==cyc[(j+1)%len(cyc)],'literal signed/multiplier control')
            es.append(e)
        need(gcd(len(cyc),sum(es))==1,'control primitive coprime totals')
        literal.append(dict(p=mult,f=f,cycle=cyc,word=es))
    need(3*213+1==5*(1<<7) and 3*35+1==2*53,'local ordinary transition')
    out['literal_controls']=literal
    return out
