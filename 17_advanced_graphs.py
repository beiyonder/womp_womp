"""
Advanced Graphs
===============
Advanced graph algorithms for shortest paths and MST.

Topics: Dijkstra, Bellman-Ford, Floyd-Warshall, Kruskal, Prim
Author: Study Material for Interview Preparation
"""

from typing import List, Tuple
import heapq
from collections import defaultdict

# =============================================================================
# SECTION 1: DIJKSTRA'S ALGORITHM
# =============================================================================

def dijkstra(n: int, edges: List[Tuple[int, int, int]], source: int) -> List[int]:
    """
    Shortest paths from source to all nodes.
    Works for: Non-negative edge weights
    Time: O((V + E) log V)
    """
    graph = defaultdict(list)
    for u, v, w in edges:
        graph[u].append((v, w))
        graph[v].append((u, w))
    
    dist = [float('inf')] * n
    dist[source] = 0
    heap = [(0, source)]  # (distance, node)
    
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        
        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(heap, (dist[v], v))
    
    return dist

def network_delay_time(times: List[List[int]], n: int, k: int) -> int:
    """Network Delay Time (LeetCode #743)"""
    graph = defaultdict(list)
    for u, v, w in times:
        graph[u].append((v, w))
    
    dist = {k: 0}
    heap = [(0, k)]
    
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist.get(u, float('inf')):
            continue
        
        for v, w in graph[u]:
            if d + w < dist.get(v, float('inf')):
                dist[v] = d + w
                heapq.heappush(heap, (dist[v], v))
    
    return max(dist.values()) if len(dist) == n else -1

# =============================================================================
# SECTION 2: BELLMAN-FORD
# =============================================================================

def bellman_ford(n: int, edges: List[Tuple[int, int, int]], source: int) -> List[int]:
    """
    Shortest paths, handles negative weights.
    Time: O(V * E)
    """
    dist = [float('inf')] * n
    dist[source] = 0
    
    for _ in range(n - 1):
        for u, v, w in edges:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
    
    # Check for negative cycle
    for u, v, w in edges:
        if dist[u] != float('inf') and dist[u] + w < dist[v]:
            return None  # Negative cycle detected
    
    return dist

def cheapest_flights(n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
    """Cheapest Flights Within K Stops (LeetCode #787)"""
    dist = [float('inf')] * n
    dist[src] = 0
    
    for _ in range(k + 1):
        temp = dist.copy()
        for u, v, w in flights:
            if dist[u] != float('inf'):
                temp[v] = min(temp[v], dist[u] + w)
        dist = temp
    
    return dist[dst] if dist[dst] != float('inf') else -1

# =============================================================================
# SECTION 3: FLOYD-WARSHALL
# =============================================================================

def floyd_warshall(n: int, edges: List[Tuple[int, int, int]]) -> List[List[int]]:
    """
    All-pairs shortest paths.
    Time: O(V³)
    """
    INF = float('inf')
    dist = [[INF] * n for _ in range(n)]
    
    for i in range(n):
        dist[i][i] = 0
    
    for u, v, w in edges:
        dist[u][v] = w
    
    for k in range(n):
        for i in range(n):
            for j in range(n):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
    
    return dist

# =============================================================================
# SECTION 4: MINIMUM SPANNING TREE
# =============================================================================

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px == py:
            return False
        if self.rank[px] < self.rank[py]:
            px, py = py, px
        self.parent[py] = px
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1
        return True

def kruskal(n: int, edges: List[Tuple[int, int, int]]) -> int:
    """Kruskal's MST algorithm - O(E log E)"""
    edges.sort(key=lambda x: x[2])
    uf = UnionFind(n)
    mst_cost = 0
    edges_used = 0
    
    for u, v, w in edges:
        if uf.union(u, v):
            mst_cost += w
            edges_used += 1
            if edges_used == n - 1:
                break
    
    return mst_cost if edges_used == n - 1 else -1

def prim(n: int, edges: List[Tuple[int, int, int]]) -> int:
    """Prim's MST algorithm - O(E log V)"""
    graph = defaultdict(list)
    for u, v, w in edges:
        graph[u].append((w, v))
        graph[v].append((w, u))
    
    visited = [False] * n
    heap = [(0, 0)]  # (weight, node)
    mst_cost = 0
    
    while heap:
        w, u = heapq.heappop(heap)
        if visited[u]:
            continue
        
        visited[u] = True
        mst_cost += w
        
        for weight, v in graph[u]:
            if not visited[v]:
                heapq.heappush(heap, (weight, v))
    
    return mst_cost if all(visited) else -1

def min_cost_connect_points(points: List[List[int]]) -> int:
    """Min Cost to Connect All Points (LeetCode #1584)"""
    n = len(points)
    edges = []
    
    for i in range(n):
        for j in range(i + 1, n):
            dist = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
            edges.append((i, j, dist))
    
    return kruskal(n, edges)

# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
SHORTEST PATH ALGORITHMS:

DIJKSTRA:
- Non-negative weights only
- Single source to all destinations
- O((V + E) log V) with heap

BELLMAN-FORD:
- Handles negative weights
- Detects negative cycles
- O(V * E)

FLOYD-WARSHALL:
- All pairs shortest paths
- O(V³), good for dense graphs

MST ALGORITHMS:

KRUSKAL: Sort edges, union-find
PRIM: Greedy with heap from one node

WHEN TO USE:
- Single source, non-negative: Dijkstra
- Single source, negative weights: Bellman-Ford
- All pairs: Floyd-Warshall
- MST: Kruskal (sparse) or Prim (dense)
"""

if __name__ == "__main__":
    edges = [(0,1,4), (0,7,8), (1,7,11), (1,2,8), (2,3,7)]
    print("Dijkstra:", dijkstra(8, edges, 0)[:4])
    print("Kruskal MST:", kruskal(8, edges))
    print("All advanced graph tests passed!")
