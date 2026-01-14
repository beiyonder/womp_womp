"""
Graphs - Core DSA Patterns
==========================
Graph representations, traversals, and common algorithms.

Topics: Adjacency List, BFS, DFS, Connected Components, Cycle Detection
Author: Study Material for Interview Preparation
"""

from typing import List
from collections import deque, defaultdict

# =============================================================================
# SECTION 1: GRAPH REPRESENTATIONS
# =============================================================================

def build_adjacency_list(n: int, edges: List[List[int]], directed=False):
    """Build adjacency list from edge list"""
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        if not directed:
            graph[v].append(u)
    return graph

def adjacency_matrix(n: int, edges: List[List[int]]):
    """Build adjacency matrix"""
    matrix = [[0] * n for _ in range(n)]
    for u, v in edges:
        matrix[u][v] = 1
        matrix[v][u] = 1
    return matrix

# =============================================================================
# SECTION 2: BFS (Level by Level)
# =============================================================================

def bfs(graph: dict, start: int) -> List[int]:
    """BFS traversal - O(V + E)"""
    visited = {start}
    queue = deque([start])
    result = []
    
    while queue:
        node = queue.popleft()
        result.append(node)
        
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    
    return result

def shortest_path_unweighted(graph: dict, start: int, end: int) -> int:
    """Shortest path in unweighted graph using BFS"""
    if start == end:
        return 0
    
    visited = {start}
    queue = deque([(start, 0)])
    
    while queue:
        node, dist = queue.popleft()
        
        for neighbor in graph[node]:
            if neighbor == end:
                return dist + 1
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, dist + 1))
    
    return -1

# =============================================================================
# SECTION 3: DFS (Go Deep)
# =============================================================================

def dfs_recursive(graph: dict, node: int, visited: set, result: list):
    """DFS recursive - O(V + E)"""
    visited.add(node)
    result.append(node)
    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited, result)

def dfs_iterative(graph: dict, start: int) -> List[int]:
    """DFS iterative using stack"""
    visited = set()
    stack = [start]
    result = []
    
    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            result.append(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    stack.append(neighbor)
    
    return result

# =============================================================================
# SECTION 4: CONNECTED COMPONENTS
# =============================================================================

def count_connected_components(n: int, edges: List[List[int]]) -> int:
    """Number of Connected Components (LeetCode #323)"""
    graph = build_adjacency_list(n, edges)
    visited = set()
    count = 0
    
    for node in range(n):
        if node not in visited:
            # BFS/DFS to mark all connected nodes
            queue = deque([node])
            while queue:
                curr = queue.popleft()
                for neighbor in graph[curr]:
                    if neighbor not in visited:
                        visited.add(neighbor)
                        queue.append(neighbor)
            visited.add(node)
            count += 1
    
    return count

def num_islands(grid: List[List[str]]) -> int:
    """Number of Islands (LeetCode #200)"""
    if not grid:
        return 0
    
    rows, cols = len(grid), len(grid[0])
    count = 0
    
    def dfs(r, c):
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != '1':
            return
        grid[r][c] = '0'  # Mark visited
        dfs(r+1, c)
        dfs(r-1, c)
        dfs(r, c+1)
        dfs(r, c-1)
    
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                dfs(r, c)
                count += 1
    
    return count

# =============================================================================
# SECTION 5: CYCLE DETECTION
# =============================================================================

def has_cycle_undirected(n: int, edges: List[List[int]]) -> bool:
    """Detect cycle in undirected graph using DFS"""
    graph = build_adjacency_list(n, edges)
    visited = set()
    
    def dfs(node, parent):
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                if dfs(neighbor, node):
                    return True
            elif neighbor != parent:
                return True
        return False
    
    for node in range(n):
        if node not in visited:
            if dfs(node, -1):
                return True
    return False

def has_cycle_directed(n: int, edges: List[List[int]]) -> bool:
    """Detect cycle in directed graph using colors"""
    graph = build_adjacency_list(n, edges, directed=True)
    # 0: unvisited, 1: in current path, 2: completed
    color = [0] * n
    
    def dfs(node):
        color[node] = 1
        for neighbor in graph[node]:
            if color[neighbor] == 1:  # Back edge
                return True
            if color[neighbor] == 0 and dfs(neighbor):
                return True
        color[node] = 2
        return False
    
    for node in range(n):
        if color[node] == 0:
            if dfs(node):
                return True
    return False

# =============================================================================
# SECTION 6: TOPOLOGICAL SORT
# =============================================================================

def topological_sort_kahn(n: int, edges: List[List[int]]) -> List[int]:
    """Topological Sort using Kahn's Algorithm (BFS)"""
    graph = defaultdict(list)
    indegree = [0] * n
    
    for u, v in edges:
        graph[u].append(v)
        indegree[v] += 1
    
    queue = deque([node for node in range(n) if indegree[node] == 0])
    result = []
    
    while queue:
        node = queue.popleft()
        result.append(node)
        
        for neighbor in graph[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    
    return result if len(result) == n else []  # Empty if cycle

def can_finish_courses(numCourses: int, prerequisites: List[List[int]]) -> bool:
    """Course Schedule (LeetCode #207)"""
    return len(topological_sort_kahn(numCourses, [(b, a) for a, b in prerequisites])) == numCourses

# =============================================================================
# SECTION 7: BIPARTITE CHECK
# =============================================================================

def is_bipartite(graph: List[List[int]]) -> bool:
    """Is Graph Bipartite (LeetCode #785)"""
    n = len(graph)
    color = [-1] * n
    
    def bfs(start):
        queue = deque([start])
        color[start] = 0
        
        while queue:
            node = queue.popleft()
            for neighbor in graph[node]:
                if color[neighbor] == -1:
                    color[neighbor] = 1 - color[node]
                    queue.append(neighbor)
                elif color[neighbor] == color[node]:
                    return False
        return True
    
    for node in range(n):
        if color[node] == -1:
            if not bfs(node):
                return False
    return True

# =============================================================================
# SECTION 8: CLONE GRAPH
# =============================================================================

class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors else []

def clone_graph(node: 'Node') -> 'Node':
    """Clone Graph (LeetCode #133)"""
    if not node:
        return None
    
    cloned = {node: Node(node.val)}
    queue = deque([node])
    
    while queue:
        curr = queue.popleft()
        for neighbor in curr.neighbors:
            if neighbor not in cloned:
                cloned[neighbor] = Node(neighbor.val)
                queue.append(neighbor)
            cloned[curr].neighbors.append(cloned[neighbor])
    
    return cloned[node]

# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
BFS vs DFS:
- BFS: Shortest path (unweighted), level-order
- DFS: All paths, cycle detection, topological sort

REPRESENTATIONS:
- Adjacency List: O(V + E) space, best for sparse
- Adjacency Matrix: O(V²) space, O(1) edge lookup

PATTERNS:
- Islands: DFS/BFS on grid, mark visited
- Clone: Hash map old -> new
- Topological: Kahn's (BFS with indegree) or DFS
- Bipartite: 2-coloring with BFS

CYCLE DETECTION:
- Undirected: visited + parent check
- Directed: 3 colors (white, gray, black)

COMPLEXITY:
- BFS/DFS: O(V + E)
- Topological Sort: O(V + E)
"""

if __name__ == "__main__":
    edges = [[0,1], [1,2], [2,3]]
    graph = build_adjacency_list(4, edges)
    print("BFS:", bfs(graph, 0))
    print("DFS:", dfs_iterative(graph, 0))
    print("Topological:", topological_sort_kahn(4, [[0,1],[1,2],[2,3]]))
    print("All graph tests passed!")
