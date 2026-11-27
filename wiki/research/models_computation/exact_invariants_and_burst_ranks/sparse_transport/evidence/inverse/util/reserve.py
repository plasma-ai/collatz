"""Exact finite arithmetic checks for the inverse transport construction."""

from collections import deque
from util.common import Q, all_smaller_incoming, height, require


def verify_incoming():
    bound = 1024
    direct = {}
    for j in range(1,11):
        for v in range(1, (bound >> j)+1, 2):
            if v % 3 and height((j,v)) < bound:
                direct.setdefault(Q((j,v)),set()).add((j,v))
    for target, expected in direct.items():
        got,_ = all_smaller_incoming(target,bound)
        require({tuple(p['state']) for p in got} == expected,
                'all-tail incoming enumeration differs from direct enumeration')
    return {'bound':bound,'states':sum(map(len,direct.values())),
            'targets':len(direct)}

def reserve_actual():
    results=[]
    for j in range(2,8):
        for d in range(1,5):
            v=pow(2,1-j,3**d)
            if not v%2:
                v+=3**d
            h=2**j*v-1
            for i in range(j+1):
                root=2**(j-i)*3**i*v-1
                queue=deque([(root,0,0)])
                checked=0
                # Finite check of the all-clock proof, not its warrant.
                while queue:
                    n,a,q=queue.popleft()
                    require(n>=h,'reserve barrier violation')
                    checked+=1
                    if a==20:
                        continue
                    queue.append((2*n,a+1,q))
                    if n%3==2 and q<i+d:
                        queue.append(((2*n-1)//3,a+1,q+1))
                results.append({'j':j,'i':i,'d':d,'checks':checked})
    return results
