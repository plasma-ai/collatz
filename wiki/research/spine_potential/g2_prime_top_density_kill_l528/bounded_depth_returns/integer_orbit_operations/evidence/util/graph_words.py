"""Complete finite output languages of the retained labelled graph."""

def output_words(graph, length):
    states = {(start, ()) for start in graph}
    for _ in range(length):
        states = {(nxt, word+(output,))
                  for at, word in states
                  for nxt, _, output in graph[at]}
    return sorted({word for _, word in states})
