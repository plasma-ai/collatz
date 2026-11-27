"""Deterministic arithmetic inputs; no cached output or external path is read."""
import random
from fixtures import pred

P, Q, R = 243, 128, 115


def least_y_source(word):
    r, yn, n = 0, 0, 0
    for e in word:
        k = ((-e-yn)*pow(P, -n, Q)) % Q
        r += Q**n*k
        yn += P**n*k
        yn = (P*yn+R*e)//Q
        n += 1
    return r


def y_orbit(y0, length):
    ys, es = [y0], []
    for _ in range(length):
        e = (-ys[-1]) % Q
        if e not in (0, 1):
            return None, None
        ys.append((P*ys[-1]+R*e)//Q)
        es.append(e)
    return ys, es


def switch_source(g):
    w0 = R*pow(Q, -(g+1), P*P) % (P*P)
    want = 106*pow(Q, -g, R) % R
    wb = w0+P*P*((want-w0)*pow(P*P, -1, R) % R)
    for k in range(3):
        w = wb+k*R*P*P
        y0 = Q*((Q**(g+1)*w-R)//(P*P))
        t0 = (y0+9)//R
        if pred(t0)[0] is None:
            return t0, w
    raise ArithmeticError('three lifts must avoid two predecessor classes')


def bounded_run_source():
    rng = random.Random(10907)
    word = ''.join('01' if rng.randrange(2)==0 else '10' for _ in range(4096))
    digits = [9-int(e) for e in word]
    deposit = 0
    for j, d in enumerate(digits):
        deposit = P*deposit+d*(1 << (7*j))
    modulus = 1 << (7*len(digits))
    t = deposit*pow(pow(P, len(digits), modulus), -1, modulus) % modulus or modulus
    return word, t


def reset_input(length=40):
    ds = [6+i+i.bit_count()%2 for i in range(length+1)]
    ss = [0]
    for d in ds:
        ss.append(ss[-1]+d)
    tt = [ss[i]+i+ds[i]-6 for i in range(length+1)]
    ee = [0]
    for i in range(length):
        ee.append(3**ds[i]*ee[-1]+2**tt[i])
    modulus = 2**tt[length]
    source = -ee[length]*pow(3**ss[length], -1, modulus) % modulus or modulus
    return source, ds, ss, tt, ee
