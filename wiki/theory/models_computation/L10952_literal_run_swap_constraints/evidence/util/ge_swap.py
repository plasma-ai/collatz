"""GE_bin run-swap: (m,s)=(128^j mu,+1) -> j d=0 blocks -> flip -> (128^R mu'',-1)."""
BLK = {'1101110', '1110110'}

def T(n):
    if n <= 1:
        raise ValueError('halt guard')
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2

def word7(n):
    w = ''
    for _ in range(7):
        w += str(n % 2)
        n = T(n)
    return (w, n)

def member(j, R, t=0):
    M = 128 ** (R + 1)
    base = -2 * pow(243, -(j + 1), M) % M
    for tt in range(t, t + 115):
        mu = base + M * tt
        m = 128 ** j * mu
        if (13 * m + 1) % 115 == 98 % 115:
            return (m, mu)
    raise ValueError

def run(j, R):
    m, mu = member(j, R)
    nu = 128 * m + 1
    if not (18 * nu - 269) % 115 == 0:
        raise ValueError('Exact obligation failed: (18 * nu - 269) % 115 == 0')
    n = (18 * nu - 269) // 115
    if not n > 0:
        raise ValueError('Exact obligation failed: n > 0')
    blocks = 0
    s = 1
    seq = []
    while blocks < j + 1 + R:
        w, n2 = word7(n)
        if not w in BLK:
            raise ValueError((j, R, blocks, w))
        nu2 = 115 * n2 + 269
        if not nu2 % 18 == 0:
            raise ValueError('Exact obligation failed: nu2 % 18 == 0')
        nu2 //= 18
        seq.append(nu2)
        n = n2
        blocks += 1
    nu_after = seq[j]
    s2 = 1 if nu_after % 128 == 1 else -1
    m2 = (nu_after - s2) // 128
    if not (s2 == -1 and m2 % 128 ** R == 0):
        raise ValueError('Exact obligation failed: s2 == -1 and m2 % 128 ** R == 0')
    return True
cnt = 0
for j in range(0, 25):
    for R in range(0, 25):
        run(j, R)
        cnt += 1
print('GE swap instances verified on original integers:', cnt)
