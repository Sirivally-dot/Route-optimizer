import heapq
import sys

# Dijkstra's Algorithm
def dijkstra(graph, start):
    n = len(graph)
    dist = [sys.maxsize] * n
    dist[start] = 0
    pq = [(0, start)]  # (distance, node)

    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v in range(n):
            if graph[u][v] != 0:  # if there is an edge
                new_dist = dist[u] + graph[u][v]
                if new_dist < dist[v]:
                    dist[v] = new_dist
                    heapq.heappush(pq, (dist[v], v))
    return dist


# A* Algorithm
def astar(graph, heuristics, start):
    n = len(graph)
    dist = [sys.maxsize] * n
    f = [sys.maxsize] * n
    visited = [False] * n
    dist[start] = 0
    f[start] = heuristics[start]
    pq = [(f[start], start)]

    while pq:
        _, u = heapq.heappop(pq)
        if visited[u]:
            continue
        visited[u] = True

        for v in range(n):
            if graph[u][v] != 0 and not visited[v]:
                new_dist = dist[u] + graph[u][v]
                if new_dist < dist[v]:
                    dist[v] = new_dist
                    f[v] = dist[v] + heuristics[v]
                    heapq.heappush(pq, (f[v], v))
    return dist


# Dynamic Programming for TSP
def tsp(mask, pos, dist, dp):
    n = len(dist)
    if mask == (1 << n) - 1:  # all cities visited
        return dist[pos][0]  # return to start

    if dp[mask][pos] != -1:
        return dp[mask][pos]

    ans = sys.maxsize
    for city in range(n):
        if not (mask & (1 << city)):
            new_ans = dist[pos][city] + tsp(mask | (1 << city), city, dist, dp)
            ans = min(ans, new_ans)

    dp[mask][pos] = ans
    return ans


if __name__ == "__main__":
    # Sample graph
    graph = [
        [0, 10, 15, 20],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [20, 25, 30, 0]
    ]

    heuristics = [10, 5, 2, 1]  # sample heuristics for A*

    # Dijkstra's Algorithm
    print("Dijkstra's Algorithm:")
    dist_dijkstra = dijkstra(graph, 0)
    for i, d in enumerate(dist_dijkstra):
        print(f"Distance from node 0 to node {i} is {d}")

    # A* Algorithm
    print("\nA* Algorithm:")
    dist_astar = astar(graph, heuristics, 0)
    for i, d in enumerate(dist_astar):
        print(f"Distance from node 0 to node {i} is {d}")

    # TSP Problem
    print("\nDynamic Programming for TSP:")
    n = len(graph)
    dp = [[-1] * n for _ in range(1 << n)]
    result = tsp(1, 0, graph, dp)
    print("The shortest route cost is:", result)
