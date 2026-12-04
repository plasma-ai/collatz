"""Replay both extension lifts at the retained fourteen cylinder levels."""
import json
from fractions import Fraction
from pathlib import Path


def need(ok, detail):
    if not ok:
        raise ValueError(detail)


def literal(n, address):
    words = ('1101110', '1110110')
    for block in address:
        for bit in words[int(block)]:
            need(n % 2 == int(bit), 'literal parity')
            n = (3*n+1)//2 if n % 2 else n//2
    return n


def verify():
    root = next(path for path in Path(__file__).resolve().parents
                if (path / 'pyproject.toml').is_file())
    retained = root / 'wiki/theory/g2_divergence/L4895_binary_block_source_prices/evidence/assets/ge_bin.json'
    expected = json.loads(retained.read_text())
    need(expected['words'] == ['1101110', '1110110'], 'retained block convention')
    need(len(expected['rows']) == 14, 'retained depth')
    p, q = 243, 128
    deposits, residues = (287, 251), (91, 39)
    nodes = [(0, 0, '')]
    edges = zeros = 0
    for k in range(14):
        modulus, multiplier = q**k, p**k
        inverse = pow(multiplier, -1, q)
        next_inverse = pow(p**(k+1), -1, q**(k+1))
        children = []
        for r, b, word in nodes:
            numerator = multiplier*r+b
            need(numerator % modulus == 0, 'parent affine row')
            endpoint = numerator//modulus
            lifts = [(c-endpoint)*inverse % q for c in residues]
            need((lifts[0]-lifts[1]) % q == 52*inverse % q, 'two lift difference')
            need(sum(j == 0 for j in lifts) <= 1, 'at most one free extension')
            for bit, j in enumerate(lifts):
                next_b = p*b+modulus*deposits[bit]
                next_r = -next_b*next_inverse % (q*modulus)
                need(next_r == r+modulus*j, 'full original lift price')
                need((endpoint+multiplier*j) % q == residues[bit], 'actual terminal residue')
                children.append((next_r, next_b, word+str(bit)))
                edges += 1
                zeros += j == 0
                if k < 5:
                    fixed = -Fraction(next_b, p**(k+1)-q**(k+1))
                    need(fixed < 0, 'periodic fixed source is negative')
                    need(q**(k+1)*fixed == p**(k+1)*fixed+next_b, 'periodic fixed equation')
        nodes = children
        r, b, word = min(nodes)
        row = expected['rows'][k]
        actual = dict(blocks=k+1, cylinders=len(nodes), least_source=r,
                      address=word, bits=r.bit_length())
        need(actual == row, 'retained minimum at depth '+str(k+1))
        end = literal(r, word)
        need(q**(k+1)*end == p**(k+1)*r+b, 'same-source minimum replay')
    need(edges == 32766 and zeros == 268, 'all retained extension counts')
    n, word = 9197231643956315, '010011010'
    endpoint = literal(n, word)
    need(endpoint == 2945939749828979323 and endpoint % q == 123,
         'nine-block terminal state')
    lifts = [(c-endpoint)*pow(p**9, -1, q) % q for c in residues]
    need(lifts == [32, 36], 'nine-block original extension prices')
    for bit, j in enumerate(lifts):
        literal(n+q**9*j, word+str(bit))
