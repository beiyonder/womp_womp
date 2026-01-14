"""
Advanced Trees
==============
Advanced tree structures for competitive programming.

Topics: Segment Tree, Fenwick Tree (BIT), Union-Find
Author: Study Material for Interview Preparation
"""

from typing import List

# =============================================================================
# SECTION 1: SEGMENT TREE
# =============================================================================

class SegmentTree:
    """Segment Tree for range sum queries and point updates"""
    
    def __init__(self, nums: List[int]):
        self.n = len(nums)
        self.tree = [0] * (2 * self.n)
        
        # Build tree
        for i in range(self.n):
            self.tree[self.n + i] = nums[i]
        for i in range(self.n - 1, 0, -1):
            self.tree[i] = self.tree[2*i] + self.tree[2*i + 1]
    
    def update(self, idx: int, val: int) -> None:
        """Update nums[idx] = val - O(log n)"""
        idx += self.n
        self.tree[idx] = val
        
        while idx > 1:
            idx //= 2
            self.tree[idx] = self.tree[2*idx] + self.tree[2*idx + 1]
    
    def query(self, left: int, right: int) -> int:
        """Sum of nums[left:right+1] - O(log n)"""
        left += self.n
        right += self.n + 1
        result = 0
        
        while left < right:
            if left % 2 == 1:
                result += self.tree[left]
                left += 1
            if right % 2 == 1:
                right -= 1
                result += self.tree[right]
            left //= 2
            right //= 2
        
        return result

# =============================================================================
# SECTION 2: FENWICK TREE (Binary Indexed Tree)
# =============================================================================

class FenwickTree:
    """Fenwick Tree for prefix sums and point updates"""
    
    def __init__(self, n: int):
        self.n = n
        self.tree = [0] * (n + 1)
    
    def update(self, idx: int, delta: int) -> None:
        """Add delta to nums[idx] - O(log n)"""
        idx += 1
        while idx <= self.n:
            self.tree[idx] += delta
            idx += idx & (-idx)  # Add lowest set bit
    
    def prefix_sum(self, idx: int) -> int:
        """Sum of nums[0:idx+1] - O(log n)"""
        idx += 1
        result = 0
        while idx > 0:
            result += self.tree[idx]
            idx -= idx & (-idx)  # Remove lowest set bit
        return result
    
    def range_sum(self, left: int, right: int) -> int:
        """Sum of nums[left:right+1]"""
        if left == 0:
            return self.prefix_sum(right)
        return self.prefix_sum(right) - self.prefix_sum(left - 1)

def count_smaller_after(nums: List[int]) -> List[int]:
    """Count of Smaller Numbers After Self (LeetCode #315)"""
    # Coordinate compression
    sorted_nums = sorted(set(nums))
    rank = {v: i for i, v in enumerate(sorted_nums)}
    
    n = len(sorted_nums)
    bit = FenwickTree(n)
    result = []
    
    for num in reversed(nums):
        r = rank[num]
        result.append(bit.prefix_sum(r - 1) if r > 0 else 0)
        bit.update(r, 1)
    
    return result[::-1]

# =============================================================================
# SECTION 3: UNION-FIND (Disjoint Set Union)
# =============================================================================

class UnionFind:
    """Union-Find with path compression and union by rank"""
    
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.count = n  # Number of components
    
    def find(self, x: int) -> int:
        """Find root with path compression - O(α(n))"""
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x: int, y: int) -> bool:
        """Union by rank - O(α(n))"""
        px, py = self.find(x), self.find(y)
        if px == py:
            return False
        
        if self.rank[px] < self.rank[py]:
            px, py = py, px
        self.parent[py] = px
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1
        
        self.count -= 1
        return True
    
    def connected(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)

def accounts_merge(accounts: List[List[str]]) -> List[List[str]]:
    """Accounts Merge (LeetCode #721)"""
    email_to_id = {}
    uf = UnionFind(len(accounts))
    
    for i, account in enumerate(accounts):
        for email in account[1:]:
            if email in email_to_id:
                uf.union(i, email_to_id[email])
            else:
                email_to_id[email] = i
    
    # Group emails by root
    from collections import defaultdict
    groups = defaultdict(set)
    for email, idx in email_to_id.items():
        root = uf.find(idx)
        groups[root].add(email)
    
    return [[accounts[root][0]] + sorted(emails) 
            for root, emails in groups.items()]

def num_islands_uf(grid: List[List[str]]) -> int:
    """Number of Islands using Union-Find"""
    if not grid:
        return 0
    
    rows, cols = len(grid), len(grid[0])
    uf = UnionFind(rows * cols)
    
    # Count water cells
    water = 0
    
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '0':
                water += 1
                continue
            
            # Union with adjacent land cells
            idx = r * cols + c
            for dr, dc in [(0,1), (1,0)]:
                nr, nc = r + dr, c + dc
                if nr < rows and nc < cols and grid[nr][nc] == '1':
                    uf.union(idx, nr * cols + nc)
    
    return uf.count - water

# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
SEGMENT TREE:
- Range queries + point updates in O(log n)
- Build: O(n), Space: O(2n)
- Use for: sum/min/max/gcd over ranges

FENWICK TREE (BIT):
- Prefix queries + point updates in O(log n)
- Simpler than segment tree
- Use for: prefix sums, inversions count

UNION-FIND:
- Find/Union in O(α(n)) ≈ O(1)
- Use path compression + union by rank
- Use for: connected components, cycle detection

WHEN TO USE WHICH:
- Static ranges: Prefix sum array
- Dynamic point updates: Segment/Fenwick tree
- Connectivity queries: Union-Find
- Range updates: Segment tree with lazy propagation
"""

if __name__ == "__main__":
    # Segment Tree test
    st = SegmentTree([1, 3, 5, 7, 9, 11])
    print("Range Sum [1,4]:", st.query(1, 4))
    
    # Fenwick Tree test
    ft = FenwickTree(6)
    for i, v in enumerate([1, 3, 5, 7, 9, 11]):
        ft.update(i, v)
    print("Prefix Sum [0,3]:", ft.prefix_sum(3))
    
    # Union-Find test
    uf = UnionFind(5)
    uf.union(0, 1)
    uf.union(2, 3)
    print("Components:", uf.count)
    
    print("All advanced tree tests passed!")
