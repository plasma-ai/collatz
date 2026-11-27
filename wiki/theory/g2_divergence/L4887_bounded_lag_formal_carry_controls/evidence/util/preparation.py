"""Exact backward cylinders and forward negative-band preparation."""
from fractions import Fraction as F
from carry import step, replay

def residue(frac,modulus):
    return frac.numerator*pow(frac.denominator,-1,modulus)%modulus


def preparation(d, back_depth, cap, start_c=-2690010):
    forward_depth=3*d//2-back_depth
    start=(-5,start_c)
    modulus=1<<d; backward={}
    for i in range(d):
        for j in range(i+1,d):
            if max(i,j-i-1,d-j-1)>d//2: continue
            threshold=-27*(F(2,3)**i+3*F(2,3)**j)
            key=(-3,residue(threshold,modulus))
            row=(threshold,'',[i,j])
            if key not in backward or threshold>backward[key][0]: backward[key]=row
    # The same band also allows one interruption, starting at a=-3 or -4.
    for a in (-4,-3):
        for i in range(d):
            if max(i,d-i-1)>d//2: continue
            threshold=-(3**(-a))*F(2,3)**i
            key=a,residue(threshold,modulus)
            row=(threshold,'',[i])
            if key not in backward or threshold>backward[key][0]: backward[key]=row
    initial=dict(backward); counts=[len(backward)]
    for k in range(back_depth):
        mm=2*modulus; previous={}
        for (aa,r),(theta,word,positions) in backward.items():
            for e in (0,1):
                for f in (0,1):
                    a=aa-f+e
                    if not -5<=a<=-3: continue
                    exponent=f+min(a,0)-min(aa,0)
                    D=3**exponent
                    J=3**max(-aa,0)*(1-f)-3**max(aa,0)*(1-e)
                    rr=(2*r-J)*pow(D,-1,mm)%mm
                    th=(2*theta-J)/D
                    key=a,rr
                    if key not in previous or th>previous[key][0]:
                        previous[key]=(th,str(e)+word,positions)
        backward=previous; modulus=mm; counts.append(len(backward))
    forward={start:None}; frontier=[start]; hit=None; checked=0; capped=False
    for depth in range(forward_depth+1):
        for s in frontier:
            checked+=1
            key=s[0],s[1]%modulus
            if key in backward and s[1]<backward[key][0]:
                hit=s,backward[key],depth; break
            # Include preparations shorter than back_depth.
            key=s[0],s[1]%(1<<d)
            if depth<back_depth and key in initial and s[1]<initial[key][0]:
                hit=s,initial[key],depth; break
        if hit or depth==forward_depth: break
        nxt=[]
        for s in frontier:
            for e in (0,1):
                a,c,_=step(*s,e); ns=a,c
                if not -5<=a<=-3 or c>=0 or ns in forward: continue
                forward[ns]=s,str(e); nxt.append(ns)
                if len(forward)>=cap: capped=True; break
            if capped: break
        frontier=nxt
        if capped: break
    result=dict(d=d,backward_clocks=back_depth,forward_clocks=forward_depth,
                start=list(start),
                family='all one or two interruptions in [-5,-3], input runs <= d/2',
                complete_forward_depth=depth,
                backward_counts=counts,forward_states=len(forward),checked=checked,
                status='found' if hit else 'state cap' if capped else
                       f'no preparation of length at most {3*d//2}')
    if hit:
        s,(theta,suffix,positions),depth=hit; pieces=[]
        while forward[s] is not None:
            s,e=forward[s]; pieces.append(e)
        prep=''.join(reversed(pieces))+suffix
        entry=replay(start,prep)[0]
        end,fs,states=replay(start,prep+'1'*d)
        if any(c>=0 or not -5<=a<=-3 for a,c in states):
            raise AssertionError('negative band')
        burst=fs[-d:]
        if burst.count('0')!=len(positions) or max(map(len,burst.split('0')))>d//2:
            raise AssertionError('burst')
        result.update(prep_word=prep,prep_length=len(prep),positions=positions,
                      entry=entry,end=end,input_word=fs)
    if capped:
        raise ArithmeticError('incomplete preparation search')
    return result
