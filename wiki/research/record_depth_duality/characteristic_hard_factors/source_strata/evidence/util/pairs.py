"""Explicit replay of the held L9540 no-AA close-pair construction."""
from util import strata as ss
def small_separation(word):
    """A pair of actual survivors a constant distance apart, at large sources."""
    if not 'AA' not in word:
        raise ArithmeticError("Certificate obligation failed: 'AA' not in word")
    k = len(word)
    prescribed = {}
    for i, ch in enumerate(word):
        if ch == 'B':
            following = word[i + 1] if i + 1 < k else 'B'
            prescribed[i] = -1 if following == 'B' else 0
    modulus = 3 ** k
    residue = sum((prescribed[i] * a for i, a in ss.data(word))) % modulus
    d = residue or modulus
    delta = 3 if word[0] == 'A' else 2
    left, right = (d, d + delta)
    for i, ch in enumerate(word):
        if not right - left == (3 if ch == 'A' else 2):
            raise ArithmeticError("Certificate obligation failed: right - left == (3 if ch == 'A' else 2)")
        if ch == 'B':
            if not left % 3 == prescribed[i] % 3:
                raise ArithmeticError('Certificate obligation failed: left % 3 == prescribed[i] % 3')
        left = ss.st.step(left, ch)
        right = ss.st.step(right, ch)
        if not (left is not None and right is not None and (left > 0) and (right > 0)):
            raise ArithmeticError('Certificate obligation failed: left is not None and right is not None and (left > 0) and (right > 0)')
    if not right - left == 2:
        raise ArithmeticError('Certificate obligation failed: right - left == 2')
    return {'word_length': k, 'source': str(d), 'second_source': str(d + delta), 'entrance_separation': delta, 'outputs': [str(left), str(right)]}
