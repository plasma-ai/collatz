"""Literal native words, complete finite graphs, and exact failure checks."""

from fractions import Fraction as F

from tools import Checker

CHECKER = Checker(quiet=True)


def need(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)


def step(x, a=3, b=1):
    return (a*x+b)//2 if x % 2 else x//2


def inverse(x, a=3, b=1):
    out = [(2*x, '0')]
    if (2*x-b) % a == 0 and (2*x-b)//a > 0:
        out.append(((2*x-b)//a, '1'))
    return out


def row(word, a=3, b=1):
    odds = carry = 0
    for i, bit in enumerate(word):
        if bit == '1':
            odds += 1
            carry *= a
        else:
            carry += b*2**i
    return odds, carry


def trace(x, word, a=3, b=1):
    values = [x]
    for bit in word:
        need(x > 0 and x % 2 == int(bit), 'positive literal branch')
        x = step(x, a, b)
        values.append(x)
    need(x > 0, 'positive literal endpoint')
    return values


def original(n, t, a=3, b=1):
    x = n
    word = ''
    for _ in range(t):
        word += str(x % 2)
        x = step(x, a, b)
    return x, word, F(a)**word.count('1') / F(2)**t


def full_guard(n, t, u, word, a=3, b=1):
    root, orig, _ = original(n, t, a, b)
    need(trace(u, word, a, b)[-1] == root, 'same actual endpoint')
    s, c = row(orig, a, b)
    S, C = row(word, a, b)
    Y, U = (a-2)*n+b, (a-2)*u+b
    rhs = (F(2)**(len(word)-t)*(a**s*Y+c)-C)/a**S
    need(rhs == U, 'full original conductor and shifted offset')
    need((U-b) % (a-2) == 0, 'native source lattice')
    return F(2)**(len(word)-t)*F(a)**(s-S)


def graph(root, height, a=3, b=1):
    """Every ancestor reachable without leaving the finite height interval."""
    need(0 < root <= height, 'root inside the declared graph')
    words = {root: ''}
    todo = [root]
    while todo:
        x = todo.pop()
        for y, bit in inverse(x, a, b):
            if y <= height and y not in words:
                words[y] = bit+words[x]
                todo.append(y)
        need(len(words) <= 200000, 'finite graph state budget not exhausted')
    return words


class Frontier:
    """Save all cut children, and retain words to recorded original contacts."""

    def __init__(self, n, a=3, b=1):
        self.n, self.a, self.b = n, a, b
        self.visited = {}
        self.pending = {}
        self.height = 0

    def seed(self, x, t):
        if x not in self.visited:
            self.pending.setdefault(x, (t, ''))

    def expand(self, height):
        need(height >= self.height, 'nondecreasing persistent envelope')
        self.height = height
        todo = [x for x in self.pending if x <= height]
        while todo:
            x = todo.pop()
            if x in self.visited or x not in self.pending:
                continue
            t, word = self.pending.pop(x)
            self.visited[x] = (t, word)
            need(len(self.visited) <= 200000, 'persistent state budget not exhausted')
            for y, bit in inverse(x, self.a, self.b):
                if y in self.visited:
                    continue
                self.pending.setdefault(y, (t, bit+word))
                if y <= height:
                    todo.append(y)

    def replay(self):
        for u, (t, word) in self.visited.items():
            full_guard(self.n, t, u, word, self.a, self.b)
