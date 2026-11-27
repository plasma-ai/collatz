"""Iterative strongly connected component decomposition."""


def tarjan(succ):
    index = {}
    low = {}
    onst = set()
    st = []
    comp = {}
    idx = 0
    ncomp = 0
    for root in succ:
        if root in index:
            continue
        stack = [(root, 0)]
        index[root] = low[root] = idx
        idx += 1
        st.append(root)
        onst.add(root)
        while stack:
            v, i = stack[-1]
            outs = succ[v]
            if i < len(outs):
                stack[-1] = (v, i + 1)
                w = outs[i][0]
                if w not in index:
                    index[w] = low[w] = idx
                    idx += 1
                    st.append(w)
                    onst.add(w)
                    stack.append((w, 0))
                elif w in onst:
                    low[v] = min(low[v], index[w])
            else:
                stack.pop()
                if stack:
                    u = stack[-1][0]
                    low[u] = min(low[u], low[v])
                if low[v] == index[v]:
                    while True:
                        w = st.pop()
                        onst.discard(w)
                        comp[w] = ncomp
                        if w == v:
                            break
                    ncomp += 1
    return comp
