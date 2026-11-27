"""First test of the exact dyadic fuel on the variable packet recursion."""
from .common import OUTPUT, record_check

from pathlib import Path
import json

from . import incoming as c
from . import shifted_reserve as reserve

CHECKS=0


def check(ok,why):
    global CHECKS
    CHECKS+=1
    record_check(ok, locals().get('why', locals().get('reason', locals().get('context', 'exact predicate'))))
    if not ok:
        raise AssertionError(why)


def v2(n):
    check(n>0,'positive fuel argument')
    return (n&-n).bit_length()-1


def fuel(r,w):
    return v2((3**(2*r+1)-2**(3*r+2))*w+1)


def main():
    old=json.loads((OUTPUT/'exit_recursion.json').read_text())
    fixed=old['stationary_length_witness']
    r,w=3,fixed['w']
    w1=fixed['recursive_branch']['next_w']
    check(fuel(r,w1)==fuel(r,w)-(3*r+2),'exact same-r fuel drop')

    # Change r=3 to r'=4 and prescribe exact large fuel at the new endpoint.
    # The original ternary guard is retained; the residue construction only
    # constructs a counterexample to a proposed universal decrease.
    s,J=4,60
    ar,bs=3**(2*r+1),2**(3*s+2)
    Ds=3**(2*s+1)-bs
    modnext=2**(J+1)
    w1res=(2**J-1)*pow(Ds,-1,modnext)%modnext
    mod=bs*modnext
    wres=(bs*w1res-1)*pow(ar,-1,mod)%mod
    info=reserve.head_padding(3,1,r,1,3)
    ternary=3**info['original_modulus_exponent']
    w=c.crt(wres,mod,info['free_unit_residue'],ternary)
    H=3*r+2
    n=(2**(3*3+H+1)*w-(2**(3*3+1)+5*9**3))//9**3
    check(n>0 and c.valuation(n,3)==1,'positive original with valuation d')
    u=n//3
    check((4**3*u+5)%9==3,'original old-head complement')
    w1,rem=divmod(ar*w+1,bs)
    check(rem==0 and w1%2==1,'exact variable-r branch')
    check(fuel(r,w)==3*r+2 and fuel(s,w1)==J,'fuel increases on the switch')
    Z=2*3**(2*r+1)*w-5
    Z1=2*3**(2*s+1)*w1-5
    check(c.forward_word(n,'OOE'*3+'OE'+'OOE'*r)==Z,'same original reaches first endpoint')
    check(c.forward_word(Z,'OE'+'OOE'*s)==Z1,'literal r-switch macro')
    check(Z1>Z>n,'original debt remains and grows')
    out={'standing':'Author exact failure of global dyadic-fuel decrease.',
         'checks':CHECKS,'helper_checks':c.CHECKS,
         'same_r':{'r':r,'w':fixed['w'],'w_next':fixed['recursive_branch']['next_w'],
                   'fuel_before':fuel(r,fixed['w']),
                   'fuel_after':fuel(r,fixed['recursive_branch']['next_w'])},
         'switch':{'ell':3,'d':1,'r':r,'r_next':s,'n':n,'w':w,'w_next':w1,
                   'Z':Z,'Z_next':Z1,'fuel_before':fuel(r,w),'fuel_after':fuel(s,w1)}}
    (OUTPUT/'recursive_fuel.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
