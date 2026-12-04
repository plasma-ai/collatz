"""Complete fixed-length and fixed-odd-count substitution tests."""

from .common import need


def native(x, count, a=3, c=1):
    word = []
    for _ in range(count):
        bit = x % 2
        word.append(bit)
        x = (a * x + c) // 2 if bit else x // 2
    return (x, word)


def inverse_rewrite(n, length, cap=500000):
    target, source_word = native(n, length)
    odds = sum(source_word)
    evens = length - odds
    stack = [(target, odds, evens, "")]
    nodes = 0
    endpoints = []
    max_queue = 1
    while stack and nodes < cap:
        x, o, e, rev = stack.pop()
        nodes += 1
        if not o and (not e):
            h = x
            need("native(h, length)[0] == target", native(h, length)[0] == target)
            need("sum(native(h, length)[1]) == odds", sum(native(h, length)[1]) == odds)
            endpoints.append(dict(head=h, shift=n - h, word=rev[::-1]))
            continue
        if e:
            stack.append((2 * x, o, e - 1, rev + "0"))
        if o and x % 3 == 2:
            stack.append(((2 * x - 1) // 3, o - 1, e, rev + "1"))
        max_queue = max(max_queue, len(stack))
    endpoints.sort(key=lambda d: d["head"])
    return dict(
        n=n,
        length=length,
        odds=odds,
        target=target,
        source_word="".join(map(str, source_word)),
        nodes=nodes,
        complete=not stack,
        max_queue=max_queue,
        endpoints=endpoints,
    )
