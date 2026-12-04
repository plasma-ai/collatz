"""Run-swap family: n=2^j*theta-1, theta=(2^(R+1)*psi-1)/3^j, S^j(n)=2^R*psi-1."""

def odd(n):
    return n // (n & -n)

def S(n):
    return odd(3 * n + 1)

def psi_min(j, R):
    q = 3 ** j
    p = pow(2, -(R + 1), q)
    return p if p % 2 else p + q

def member(j, R, t=0):
    q = 3 ** j
    psi = psi_min(j, R) + 2 * q * t
    num = 2 ** (R + 1) * psi - 1
    if not num % q == 0:
        raise ValueError('Exact obligation failed: num % q == 0')
    theta = num // q
    if not (theta % 2 == 1 and theta > 0):
        raise ValueError('Exact obligation failed: theta % 2 == 1 and theta > 0')
    n = 2 ** j * theta - 1
    y = 2 ** R * psi - 1
    return (n, theta, psi, y)

def check(j, R, t=0):
    n, theta, psi, y = member(j, R, t)
    x = n
    vs = []
    for i in range(j):
        z = 3 * x + 1
        v = (z & -z).bit_length() - 1
        vs.append(v)
        x = z >> v
        if not (x % 3 != 0 or i == -1):
            raise ValueError('Exact obligation failed: x % 3 != 0 or i == -1')
    if not x == y:
        raise ValueError((j, R))
    if not vs == [1] * (j - 1) + [2]:
        raise ValueError((j, R, vs))
    return (n, y)
