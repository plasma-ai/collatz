"""Three exact joint size/literal-one-row tests; no universal selection claim."""
from __future__ import annotations
import json
import sys
from fractions import Fraction
from quotient_graph_probe import HERE, OUTPUT, source, normalized, require
from quotient_two_prime_tree import minimum_core

sys.set_int_max_str_digits(0)


def main():
    outputs=[]
    for name in ['quotient_graph_witness.json','quotient_cross_control_word.json',
                 'quotient_large_control_word.json']:
        w=json.loads((HERE/name).read_text())['word']
        c,xs,D=source(w)
        cuts,ts,us=normalized(w,c,xs)
        found,zeros,counts=minimum_core(us)
        d,i,j,a,b=found
        require(abs(us[i]-us[j])==d*2**a*3**b,'paid source pair')
        z=3*d+c
        e=(z&-z).bit_length()-1
        y=z>>e
        small=d<c
        row=d>c and y>c and e==2 and abs(y-d)<2*c
        require(small or row, 'joint alternative on this explicit input')
        outputs.append(dict(input=name,K=len(w),A=sum(w),G=D//c,
                            cuts=[i,j],phases=[cuts[i],cuts[j]],
                            preceding_twos=[ts[i-1],ts[j-1]],v2=a,v3=b,
                            d_ratio=str(Fraction(d,c)),small=small,
                            exponent=e,endpoint_ratio=str(Fraction(y,c)),
                            error_ratio=str(Fraction(abs(y-d),c)),one_row=row,
                            zero_pairs=zeros,tree_counts=counts))
    (OUTPUT / "quotient_joint_first_test.json").write_text(json.dumps(outputs,indent=2)+'\n')
    for row in outputs:
        print(row['input'], 'd/c',float(Fraction(row['d_ratio'])),
              'small',row['small'],'one-row',row['one_row'],
              'e',row['exponent'],'error/c',float(Fraction(row['error_ratio'])))


if __name__=='__main__':main()
