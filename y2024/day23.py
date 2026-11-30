# Task: https://adventofcode.com/2024/day/23
f = open('y2024/data/day23.txt', 'r')
lines = f.readlines()
f.close()

lines = [s.strip() for s in lines]

def parse_graph(pairs):
    edges = [tuple(pair.split('-')) for pair in pairs]
    graph = {}
    for a, b in edges:
        if a not in graph:
            graph[a] = set()
        if b not in graph:
            graph[b] = set()
        graph[a].add(b)
        graph[b].add(a)
    return graph


def part1():
    triangles = []
    graph = parse_graph(lines)

    nodes = list(graph.keys())
    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            for k in range(j + 1, len(nodes)):
                a, b, c = nodes[i], nodes[j], nodes[k]
                if b in graph[a] and c in graph[a] and c in graph[b]:
                    triangles.append(tuple(sorted([a, b, c])))

    filtered = [t for t in triangles if any(node.startswith('t') for node in t)]
    return len(filtered)


def part2():
    # https://en.wikipedia.org/wiki/Bron%E2%80%93Kerbosch_algorithm
    def bron_kerbosch(r, p, x, graph, cliques):
        if not p and not x:
            cliques.append(r)
            return
        for node in list(p):
            ns = graph[node]
            bron_kerbosch(r.union({node}), p.intersection(ns), x.intersection(ns), graph, cliques)
            p.remove(node)
            x.add(node)

    graph = parse_graph(lines)
    cliques = []
    bron_kerbosch(set(), set(graph.keys()), set(), graph, cliques)

    largest = max(cliques, key=len) if cliques else []
    return ",".join(sorted(largest))


if __name__ == "__main__":
    print()
    print("P1", part1()) 
    print("P2", part2())
