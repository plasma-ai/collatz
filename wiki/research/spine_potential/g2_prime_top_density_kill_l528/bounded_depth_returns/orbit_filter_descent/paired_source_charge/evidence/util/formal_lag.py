"""Finite checks of the explicit formal tapes; infinite claims use their proof."""


def run():
    xs, ys, starts, anchors = [], [], [], []
    blocks = 40
    for j in range(1, blocks + 1):
        starts.append(len(xs))
        xs += (
            [1] * (20 * j)
            + [0]
            + [1] * (20 * j)
            + [0]
            + [1] * (20 * j)
            + [0] * (33 * j - 2)
        )
        ys += [1] * (60 * j) + [0] * (33 * j)
        anchors.append(starts[-1] + 60 * j + 2)
    if len(xs) != len(ys) or len(xs) != 76260:
        raise ValueError('formal tape length')
    lag = 0
    for x, y in zip(xs, ys):
        lag += x - y
        if not -2 <= lag <= 0:
            raise ValueError('formal lag escaped')

    def envelope(word):
        run = E = 0
        out = [0] * len(word)
        for t in range(len(word) - 1, -1, -1):
            run = run + 1 if word[t] else 0
            E = max(3 * run, E - 2)
            out[t] = E
        return out

    ex, ey = envelope(xs), envelope(ys)
    for j, t in enumerate(anchors, 1):
        if j >= 11 and ex[t] != 0:
            raise ValueError('input envelope')
        if j < blocks and min(ey[starts[j - 1] : starts[j]]) < 60 * j:
            raise ValueError('output envelope')
        if 60 - 186 * (j + 1) >= 0:
            raise ValueError('future score monotonicity')
    if 3**20 <= 2**31:
        raise ValueError('multiplier growth')
    return len(xs)
