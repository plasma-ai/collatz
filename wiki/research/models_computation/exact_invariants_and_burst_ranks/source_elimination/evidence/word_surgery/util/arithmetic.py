"""Integer arithmetic and literal parity checks; all failures survive -O."""

from math import gcd


def require(condition, message):
    if not condition:
        raise ValueError(message)


def vp(n, p=2):
    require(isinstance(n, int) and n > 0, "valuation needs a positive integer")
    require(p in (2, 3), "unsupported valuation base")
    exponent = 0
    while n % p == 0:
        n //= p
        exponent += 1
    return exponent


def affine(word):
    """Return a,b,D with the formal word map n -> (a*n+b)/D."""
    a, b = 1, 0
    for clock, letter in enumerate(word):
        require(letter in ("O", "E"), "unknown word letter")
        if letter == "O":
            a *= 3
            b = 3 * b + 2**clock
    return a, b, 2**len(word)


def native_residue(word):
    """Construct the unique starting residue by imposing each parity bit."""
    a, b, denominator, residue = 1, 0, 1, 0
    for letter in word:
        require(letter in ("O", "E"), "unknown residue word letter")
        numerator = a * residue + b
        require(numerator % denominator == 0, "nonintegral prefix residue")
        state = numerator // denominator
        if bool(state % 2) != (letter == "O"):
            residue += denominator
        require(bool(((a * residue + b) // denominator) % 2) == (letter == "O"),
                "parity bit construction failed")
        if letter == "O":
            a, b = 3 * a, 3 * b + denominator
        denominator *= 2
    require(0 <= residue < denominator, "residue outside its modulus")
    require((a * residue + b) % denominator == 0, "final residue not integral")
    return residue, denominator


def replay(n, word, multiplier=3, constant=1):
    """Replay a word only when every integer, positive, parity guard holds."""
    require(isinstance(n, int) and n > 0, "invalid initial state")
    states = [n]
    for clock, letter in enumerate(word):
        require(letter in ("O", "E"), "unknown word letter")
        require(bool(n % 2) == (letter == "O"),
                f"parity failure at clock {clock}: state {n}, letter {letter}")
        numerator = multiplier * n + constant if letter == "O" else n
        require(numerator % 2 == 0, "nonintegral next state")
        n = numerator // 2
        require(n > 0, "nonpositive next state")
        states.append(n)
    return states


def controlled_replay(n, word, multiplier, constant):
    """Keep the exact first guard failure for a changed-map control."""
    states = [n]
    prefix = ""
    for letter in word:
        require(letter in ("O", "E"), "unknown control word letter")
        if bool(n % 2) != (letter == "O"):
            return {"native": False, "states": states, "valid_prefix": prefix}
        numerator = multiplier * n + constant if letter == "O" else n
        require(numerator % 2 == 0, "nonintegral control state")
        n = numerator // 2
        if n <= 0:
            return {"native": False, "states": states + [n],
                    "valid_prefix": prefix + letter}
        states.append(n)
        prefix += letter
    return {"native": True, "states": states, "valid_prefix": prefix}


def rho(n):
    """Canonical even, 3-free rank attached to a positive physical state."""
    require(n > 0, "rank needs a positive state")
    odd_part = n // 2**vp(n)
    reserve = vp(odd_part + 1, 3)
    return 2**reserve * ((odd_part + 1) // 3**reserve)


def original(i, w):
    require(isinstance(i, int) and i >= 3, "original reserve must be at least 3")
    require(isinstance(w, int) and w > 0 and gcd(w, 6) == 1,
            "original unit must be positive and coprime to 6")
    return 2**i * w, 3**i * w


def check_canonical_rank(Q):
    require(Q > 0 and Q % 2 == 0 and Q % 3 != 0,
            "rank must be positive, even, and 3-free")
    require(rho(Q - 1) == Q, "rank does not normalize to itself")


def trace(n, steps):
    out=[n]; word=''
    for _ in range(steps):
        word += 'O' if n%2 else 'E'
        n=(3*n+1)//2 if n%2 else n//2
        out.append(n)
    return out,word
