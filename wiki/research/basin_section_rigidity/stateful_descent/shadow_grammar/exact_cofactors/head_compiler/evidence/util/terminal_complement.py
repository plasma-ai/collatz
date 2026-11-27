"""Exact all-tail obstruction to the proposed universal zero-head compiler.

After both a peak and a scaled companion reach index 0, further u steps
preserve 2*a-b. A fixed excess l is possible iff the terminal signatures
differ by 2*l. Finite paths and prefix decoders check all earlier clocks.
"""
from pathlib import Path
import importlib.util
import json

P=Path(__file__).with_name('adaptive_decode.py')
spec=importlib.util.spec_from_file_location('adaptive',P)
A=importlib.util.module_from_spec(spec)
spec.loader.exec_module(A)
Z=A.Z
C=A.C
E=A.E


def complete(x, cap=1000000):
    original=x
    a=b=D=0
    word=''
    rows=[(x,a,b,D,word)]
    for _ in range(cap):
        if x==0:
            return dict(start=original,a=a,b=b,signature=2*a-b,word=word,rows=rows)
        c='o' if x%2 else 'u' if x%4==0 else 'p'
        word+=c
        if c=='o':
            x=(3*x+1)//2
            D*=3
            a+=1
            b+=1
        elif c=='u':
            x=3*x//4
            D=3*D+2**b
            a+=1
            b+=2
        else:
            x=(x-2)//4
            D+=2**b
            b+=2
        rows.append((x,a,b,D,word))
    raise ValueError('unresolved native trajectory, no label assigned')


def main():
    result=[]
    for h in range(1,7):
        t=h+3
        B=(3**(2**h)-1)//2**(h+2)
        peak=3**t*B-1
        path=complete(peak)
        companions=[]
        earlier=[]
        for l in range(2,t+1):
            J=A.finish(l)
            if J is None or C.counts(J)[0]>2**h:
                continue
            partner=complete(3**(t-l)*B-1)
            for x,a,b,D,g in path['rows'][1:]:
                H=Z.decode(D,b,a+l)
                if H is not None:
                    C.require(E.replay(E.state('o'*t+g), H+'V'*(t-l)+J)==2,'prefix compiler')
                    earlier.append(dict(l=l,b=b))
                    break
            target=path['signature']+2*l
            companions.append(dict(l=l,start=partner['start'],a=partner['a'],b=partner['b'],
                                   signature=partner['signature'],required_signature=target,
                                   terminal_possible=(partner['signature']==target)))
        # If partner reaches 0 later than the main trajectory, explicitly
        # check the intervening u clocks; after that, the signature is exact.
        maxB=max([path['b']]+[c['b'] for c in companions])
        x,a,b,D,g=path['rows'][-1]
        while b<maxB:
            D=3*D+2**b
            a+=1
            b+=2
            g+='u'
            for c in companions:
                H=Z.decode(D,b,a+c['l'])
                if H is not None and not any(z['l']==c['l'] for z in earlier):
                    earlier.append(dict(l=c['l'],b=b))
        obstruction=not earlier and not any(c['terminal_possible'] for c in companions)
        result.append(dict(h=h,t=t,peak=peak,terminal={k:path[k] for k in ('a','b','signature','word')},
                           companions=companions,earlier_heads=earlier,
                           no_compiler_at_any_literal_prefix=obstruction))
    C.require(result[0]['no_compiler_at_any_literal_prefix'],'all-tail h=1 exclusion')
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
