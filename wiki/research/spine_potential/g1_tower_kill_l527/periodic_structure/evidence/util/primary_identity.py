"""Primary-lift transfer identity, q in {3,5}, e=2..59, m=2..39.

All congruences are exact. This tests the native modular identity, not clock
admission, the discarded heuristic landing column, or an infinite family.
"""
from checks import check

count = 0
for q in (3, 5):
    for e in range(2, 60):
        x = 2**e
        eps = (-1)**(e+1)
        for m in range(2, 40):
            modulus = q**m
            y = pow(x, -1, modulus)
            c = ((x-eps)*y*y) % modulus
            lhs = (y*y+y**4) % modulus
            rhs = (2*(eps-c)*y+c*c-2*eps*c) % modulus
            check(lhs == rhs, 'primary lift substitution identity')
            check((x*(lhs-c*c+2*eps*c)-2*(eps-c)) % modulus == 0,
                  'equivalent coefficient congruence')
            count += 1
check(count == 4408, 'complete declared primary identity domain')
print(f'Primary lift identities: {count}')
