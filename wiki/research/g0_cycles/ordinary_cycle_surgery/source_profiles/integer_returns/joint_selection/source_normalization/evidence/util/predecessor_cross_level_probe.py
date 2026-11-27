"""Mixed inverse-level differences on an explicit complete binary source."""
from __future__ import annotations
import json
import sys
from fractions import Fraction
from quotient_graph_probe import HERE, OUTPUT, source, require
from quotient_two_prime_tree import minimum_core, core
from nonbinary_predecessor_probe import step

sys.set_int_max_str_digits(0)


def main():
    w=json.loads((HERE/'quotient_large_control_word.json').read_text())['word']
    c,xs,D=source(w)
    seeds=xs+[4*x+c for x in xs]
    require(len(set(seeds))==len(seeds),'distinct levels and source phases')
    for x,z in zip(xs,seeds[len(xs):]):
        require(step(z,c)[0]==step(x,c)[0],'same immediate successor')
    raw,raw_zeros,raw_counts=minimum_core(xs)
    best,zeros,counts=minimum_core(seeds)
    d,i,j,a,b=best
    require(abs(seeds[i]-seeds[j])==d*2**a*3**b,'exact paid mixed difference')
    y,e=step(d,c)
    out=dict(K=len(w),A=sum(w),G=D//c,seeds=len(seeds),
             raw_minimum=str(Fraction(raw[0],c)),raw_counts=raw_counts,
             min_pair=dict(i=i%len(xs),j=j%len(xs),level_i=i//len(xs),level_j=j//len(xs),
                           v2=a,v3=b,ratio=str(Fraction(d,c)),
                           small=d<c,one_row=d>c and y>c and e==2 and abs(y-d)<2*c,
                           first_exponent=e,error_ratio=str(Fraction(abs(y-d),c))),
             zeros=zeros,counts=counts)
    (OUTPUT / "predecessor_cross_level_result.json").write_text(json.dumps(out,indent=2)+'\n')
    print('K,A,seeds',len(w),sum(w),len(seeds),flush=True)
    print('raw min/c',float(Fraction(raw[0],c)),flush=True)
    print('mixed',out['min_pair']|{'ratio':float(Fraction(d,c)),'error_ratio':float(Fraction(abs(y-d),c))},flush=True)
    print('counts',counts,flush=True)


if __name__=='__main__':main()
