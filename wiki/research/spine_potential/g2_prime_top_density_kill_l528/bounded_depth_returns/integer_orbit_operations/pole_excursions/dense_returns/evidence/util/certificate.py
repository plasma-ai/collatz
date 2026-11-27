"""Replay the retained compact finite certificate without its search code.

This is an author check, not independent verification standing.
"""
import json
from pathlib import Path
from fractions import Fraction as F

from .arithmetic import need, ASSETS

require = need

def word_data(w):
    c,o = 0,0
    for i,e in enumerate(w):
        require(e in '01','bit')
        if e == '1':
            o += 1
            c = 3*c+2**i
    return len(w),o,c


def check_pair(start,end,u,v):
    L,O,cu = word_data(u)
    ll,oo,cv = word_data(v)
    require(L == ll and O == oo,'length/weight balance')
    require(64*cv-49*cu == 2**L*end-3**O*start,'whole affine identity')
    # Construct the source from the terminal integral guard, then check actual
    # integer parity at every step, rather than replaying symbolic carries.
    terminal = -end*pow(49,-1,64) % 64
    modulus = 2**(L+6)
    n = ((2**L*terminal-cu)*pow(3**O,-1,modulus)) % modulus
    n += (1+abs(start)+abs(end))*modulus
    require((49*n+start) % 64 == 0,'original division')
    m = (49*n+start)//64
    require(0<m<n,'positive original pair')
    x,y = n,m
    for e,f in zip(u,v):
        require(x%2 == int(e) and y%2 == int(f),'ordinary literal bits')
        x = (3*x+1)//2 if x%2 else x//2
        y = (3*y+1)//2 if y%2 else y//2
    require(64*y == 49*x+end,'ordinary endpoint')


def periodic_envelope(w):
    tape = w*3
    run,D = 0,0
    values = [0]*len(tape)
    for j in range(len(tape)-1,-1,-1):
        run = run+1 if tape[j] == '1' else 0
        D = max(3*run,D-2)
        values[j] = D
    return values[:len(w)]


def main():
    data = json.loads((ASSETS/'dense_return_certificate.json').read_text())
    rows,core = data['cover'],data['core']
    R = data['radius']
    require([x['residue'] for x in rows] == list(range(4096)),'complete binary cover')
    require([x['B'] for x in core] == list(range(-R,R+1)),'complete core')
    maxc = 0
    for row in rows:
        L,O,cu = word_data(row['input'])
        ll,oo,cv = word_data(row['output'])
        require(L == ll == 12 and O == oo == row['odd'] and O<=7,'policy words')
        C = 64*cv-49*cu
        require(C == row['C'],'policy constant')
        maxc = max(maxc,abs(C))
        b = row['residue']
        require((3**O*b+C)%4096 == 0,'policy divisibility')
        end = (3**O*b+C)//4096
        check_pair(b,end,row['input'],row['output'])
    require(max(max(map(len,x['input'].split('0'))) for x in rows) <= 7, 'policy input runs')
    require(maxc == data['max_abs_C'] == 4115941,'maximum policy constant')
    require(3**7*R+maxc < 4096*R and R == 2157,'invariant core and strict outer decrease')
    for row in core:
        check_pair(row['B'],1,row['input'],row['output'])
    require(all('0' in x['input'] for x in rows), 'policy rows interrupt input odd runs')
    require(max(len(x['input']) for x in core) == 74,'core length')
    require(max(max(map(len,x['input'].split('0'))) for x in core) <= 10,'core input runs')
    require(max(max(map(len,x['output'].split('0'))) for x in core) <= 11,'core output runs')
    require(all(not x['input'] or x['input'].endswith('0') for x in core),'core input endings')
    u19 = '1111011110101100010'
    v19 = '1111101111100110000'
    check_pair(1,1,u19,v19)
    require(word_data(u19)[:2] == (19,12) and 3**12 > 2**19, 'short expanding return')
    def affine(word, multiplier, injection):
        a,b = F(1),F(0)
        for bit in word:
            a,b = (multiplier*a/2,(multiplier*b+injection)/2) if bit == '1' else (a/2,b/2)
        return a,b
    residuals = []
    for q,r in ((3,1),(3,-1),(5,1)):
        au,bu = affine(u19,q,r)
        av,bv = affine(v19,q,r)
        require(av*F(49,64) == F(49,64)*au, 'short return cousin linear coefficients')
        residuals.append(av*F(1,64)+bv-F(49,64)*bu-F(1,64))
    require(residuals == [F(0),F(7153,16777216),F(701827355,16777216)], 'short return cousin constants')
    require(3**13 > 2**20 and 3**25 > 2**39, 'symbolic and conditional growth margins')
    # The symbolic control is a separate construction with no affine claim.
    for k in range(1,80):
        start, end = 10*k*k, 10*k*k+10*k
        following = 10*(k+1)*(k+1)
        K = 30*(k+1)-2*(following-end)
        require(K == 10*k+10, 'symbolic next-burst score')
        for t in range(start, following):
            if t < end:
                q = end-t
                depth = max(3*q, K-2*q)
                require(5*depth >= 3*K, 'whole symbolic burst interval')
            else:
                require(30*(k+1)-2*(following-t) >= K, 'whole symbolic gap interval')
    w = json.loads((ASSETS/'periodic_words.json').read_text())
    u,v = w['input'],w['output']
    check_pair(1,1,u,v)
    L,O,cu = word_data(u)
    _,_,cv = word_data(v)
    require((L,O) == (1803,1287),'period dimensions')
    require(u.startswith('11110'*256) and v.startswith('1'*1280+'0'),'large burst')
    require(3**O > 2**L,'positive period growth')
    for tape in (u,v):
        a,b = 1,1
        for e in tape:
            a *= 3 if e=='1' else 1
            b *= 2
            require(a>=b,'every prefix multiplier >=1')
    dx,dy = periodic_envelope(u),periodic_envelope(v)
    require(dx[0] == 12 and min(dy) == 1695 and max(dy) == 3858,'full periodic depths')
    xc,yc = -F(cu,3**O-2**L),-F(cv,3**O-2**L)
    require(xc<0 and yc<0 and 64*yc == 49*xc+1,'negative two-adic fixed sources')
    print(json.dumps({'cover':4096,'core':len(core),'radius':R,'period_length':L,
                      'period_weight':O,'input_boundary_D':dx[0],'output_D_min':min(dy),
                      'standing':'author exact replay; no infinite positive source'}))


if __name__ == '__main__':
    main()
