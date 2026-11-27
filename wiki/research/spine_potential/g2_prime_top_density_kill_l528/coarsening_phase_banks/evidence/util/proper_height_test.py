"""Exact checks accompanying the proper integer height and a literal paid pullback."""

import json
from .common import output_path

from .multijump_test import need, orbit


def J(n):
    z=n+1
    d=(z&-z).bit_length()-1
    return 2**d*(z//2**d)**9


def run(n,length):
    word=''
    for _ in range(length):
        bit=n%2
        word += 'O' if bit else 'E'
        n=(3*n+1)//2 if bit else n//2
    return n,word


def main():
    need(3**27 < 2**43, 'ternary pd-minimum margin')
    need(272**9 < 4*243**9, 'strict weighted source payment')
    residue=((115-1439)*pow(2048,-1,243))%243
    n0=1439+2048*residue
    examples=[]
    word0=None
    for h in range(4):
        n=n0+2048*243*h
        m=(272*n-419)//243
        need(n%2048 == 1439 and n%243 == 115, 'complete original source guards')
        need((272*n-419)%243 == 0 and m > n, 'larger literal integer source')
        need(64*J(m) < J(n), 'source is paid at proper height')
        endpoint,word=run(m,15)
        need(endpoint == (4131*n-1213)//2048, 'full fifteen-step endpoint')
        need((4131*n-1213)%2048 == 0, 'endpoint is integer')
        if word0 is None:
            word0=word
        need(word == word0, 'guard fixes the entire parity word')
        original=orbit(n,'self',1)
        examples.append(dict(n=n,m=m,Jn=str(J(n)),Jm=str(J(m)),endpoint=endpoint,word=word,
                             original_depth=original['d'][0],full_original_D=original['D'][0],
                             original_pd=original['D'][0] == 3*original['d'][0]))
    # The progression of m is exactly 17*2^15; this proves that the checked
    # parity residue, and therefore the affine word identity, persists.
    need((272*(2048*243))//243 == 17*2**15, 'all-parameter parity residue')
    output=dict(ternary_inequality=[str(3**27),str(2**43)],
                source_crt_residue=n0,word=word0,examples=examples,
                endpoint='(4131*n-1213)/2048',
                scope='initial proper-height payment and literal finite pullback only; no output H2 theorem')
    joining=[]
    need(2**57 < 3**36, 'common-future donor pays more than factor512')
    for h in range(4):
        n=435+648*h
        m=(256*n+15)//81
        need(n%8 == 3 and n%81 == 30, 'three-divisible donor guard')
        need((256*n+15)%81 == 0 and m > n, 'literal larger original donor')
        endpoint,word=run(m,9)
        target,_=run(n,1)
        need(word == 'OOOOOEEEE' and endpoint == target, 'full common future')
        need(512*J(m) < J(n), 'strict original J descent')
        original=orbit(n,'self',1)
        joining.append(dict(n=n,m=m,Jn=str(J(n)),Jm=str(J(m)),endpoint=endpoint,
                            word=word,original_depth=original['d'][0],
                            full_original_D=original['D'][0]))
    output['three_divisible_joining_donors']=joining
    output['joining_scope']='all n=435 mod648 have a J-lower ordinary donor joining T(n); divergence and H2 transfer if the input has them'
    output_path(__file__).write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,indent=2))


if __name__ == '__main__':
    main()
