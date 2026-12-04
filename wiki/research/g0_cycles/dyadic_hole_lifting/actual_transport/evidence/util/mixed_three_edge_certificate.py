"""Separate finite-cover check and actual-form tests of the 3-edge bound."""
from itertools import product
from pathlib import Path
import json
from transport_checks import Source,Q,need,height,form
from mixed_single_edge_checks import valuations

HERE=Path(__file__).resolve().parents[1] / 'output'
ASSETS=HERE.parent / 'assets'
HERE.mkdir(exist_ok=True)

def valid(word):
    for phase in range(4):
        occupied=set();ok=True
        for j,e in enumerate(word):
            if e!=3:continue
            block=(j+phase)//4
            if block in occupied:ok=False;break
            occupied.add(block)
        if ok:return True
    return False

def main():
    reports=[]
    for m,length in ((1,5),(2,15)):
        cert=json.loads((ASSETS/'mixed_edge_prefixes.json').read_text())[str(m)]
        leaves=cert['leaves'];covered=0
        need(cert['upper_length']==length,'specified complete finite domain')
        for rest in product((1,3),repeat=length-1):
            w=(3,)+rest
            if not valid(w):continue
            hits=[r for r in leaves if list(w[:len(r['upper'])])==r['upper']]
            need(len(hits)==1,'every admissible full prefix has exactly one obstruction leaf')
            covered+=1
        for row in leaves:
            b=Q(row['residue']);prec=row['precision'];M=2**m
            need(row['upper'][0]==3 and valid(row['upper']) and len(row['upper'])<=length, 'admissible leaf')
            need(prec==sum(row['upper'])+1, 'upper precision includes exactly the final oddness bit')
            need(0<=b<Q(2)**prec, 'canonical upper residue')
            need(valuations(b,len(row['upper']))==row['upper'],'leaf residue follows claimed upper word')
            Y=lambda x:(M*x-(3*x+1)/8)/(M-1)
            v=valuations(Y(b),len(row['forced_Y']))
            need(v==row['forced_Y'],'direct leaf virtual word')
            need(valuations(Y(b+Q(2)**prec),len(v))==v,'leaf tail perturbation check')
            need(any(e not in (1,3) for e in v) or not valid(v),'every leaf has a genuine local obstruction')
            need(all(e>=1 for e in v), 'positive forced exponents')
            need(sum(v)+1==row['required_bits']<=prec-3,'all forced bits lie within known precision')
        reports.append(dict(height_drop=m,complete_prefixes=covered,leaves=len(leaves),
                            bound_s=max(r['required_bits'] for r in leaves)-1))
    need([r['bound_s'] for r in reports]==[6,21], 'recomputed content bounds')
    witness=json.loads((ASSETS/'mixed_identity_input.json').read_text())
    src=Source(witness['word']);actual=[]
    x=lambda i:Q(src.nums[i],src.D)
    for b in (87,88):
        c=b+1;m=height(src,b)-height(src,c)
        for a in (0,1,3,5,10,20):
            f=form(src,(a,b,c));need(f is not None,'nonzero actual H form')
            need(height(src,b)-height(src,a)>=22,'actual large binary scale')
            need(f['s']<={1:6,2:21}[m],'actual 3-edge binary cap')
            C=b+24;A,B=3,1;D0=Q(2)**(height(src,B)-height(src,A))
            L=form(src,(B,A,C));need(L is not None,'nonzero actual L form')
            orientH=1 if f['coeff'][b]>0 else -1
            orientL=1 if L['coeff'][C]>0 else -1
            UH=orientH*f['u']/f['div'];UL=orientL*L['u']/L['div']
            qH=Q(2)**(height(src,b)-height(src,a));qL=Q(2)**(height(src,C)-height(src,B))
            pc=src.mu(b,C);MM=2**m
            lowM=(D0*src.mu(0,B)-src.mu(0,A))/(D0-1)
            lowBar=(D0*x(B)-x(A))/(D0-1)
            lowConstant=lowBar-lowM*x(0)
            virtual=x(C)-pc*x(b)+pc/5
            leading=UH*qH*Q(5,8)-UL*qL*(D0-1)*pc
            base=UL*qL*(D0-1)*lowM*x(0)+UH*((MM-1)*x(a)+x(c)-MM*x(b))-UL*(x(B)-x(A))
            correction=leading*(x(b)-Q(1,5))-UL*qL*(D0-1)*(virtual-lowConstant)
            need(f['value']-L['value']==base+correction,'complete H3 gap identity with both exact defects retained')
            actual.append(dict(labels=[a,b,c],height_drop=m,divisor=str(f['div']),s=f['s'],t=f['t']))
    # A direct transfer of the exponent-1 forbidden-2 step to an H word 11
    # is false. Its height gap 2 gives Y+1=(8/3)(b+1).
    b=Q(55);need(valuations(b,3)==[1,1,3],'two-edge upper first defect')
    c=(9*b+5)/4;Y=(4*c-b)/3
    need(Y+1==Q(8,3)*(b+1),'two-edge virtual initial state')
    need(valuations(Y,6)==[1,1,1,1,1,3],'first defect remains allowed after longer padding')
    out=dict(certificate_checks=reports,actual_H_tests=actual,
             multi_edge_negative_control=dict(b=str(b),Y=str(Y),prefix=valuations(Y,6)))
    (HERE/'mixed_three_edge_certificate_results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(certificate_checks=reports,actual_H_tests=len(actual),
                         multi_edge_negative_control=out['multi_edge_negative_control']),indent=2),flush=True)

if __name__=='__main__':main()
