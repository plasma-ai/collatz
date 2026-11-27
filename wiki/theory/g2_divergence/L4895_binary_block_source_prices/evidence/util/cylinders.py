"""Exact source cylinders for the two seven-letter blocks."""
def require(condition, message):
    if not condition:
        raise ValueError(message)

def T(n):
    return (3*n+1)//2 if n & 1 else n//2

def ge_bin():
    words = ['1101110', '1110110']
    Bs = []
    for w in words:
        a, b = (1, 0)
        for j, f in enumerate(w):
            if f == '1':
                a, b = (3 * a, 3 * b + 2 ** j)
        require(a == 243, 'a == 243')
        Bs.append(b)
    require(Bs == [287, 251], 'Bs == [287, 251]')
    nodes = [(0, '')]
    rows = []
    for k in range(1, 15):
        modulus = 2 ** (7 * k)
        inv = pow(243 ** k, -1, modulus)
        nodes = [(243 * b + 2 ** (7 * (k - 1)) * bb, w + str(bit)) for b, w in nodes for bit, bb in enumerate(Bs)]
        residues = [(-b * inv % modulus, w) for b, w in nodes]
        require(len({r for r, w in residues}) == 2 ** k, 'len({r for r, w in residues}) == 2 ** k')
        n, w = min(residues)
        require(n > 0 and (not rows or n >= rows[-1]['least_source']), "n > 0 and (not rows or n >= rows[-1]['least_source'])")
        value = n
        for bit in ''.join((words[int(b)] for b in w)):
            require(value & 1 == int(bit), 'value & 1 == int(bit)')
            value = T(value)
        rows.append(dict(blocks=k, cylinders=len(nodes), least_source=n, address=w, bits=n.bit_length()))
    ans = dict(words=words, block_constants=Bs, block_multiplier='243/128', rows=rows)
    return ans
