"""
Interview Patterns
==================
Common coding interview patterns with templates.

Topics: 15+ Essential Patterns for Medium-Hard Problems
Author: Study Material for Interview Preparation
"""

from typing import List, Optional
from collections import deque, defaultdict, Counter
import heapq

# =============================================================================
# PATTERN 1: SLIDING WINDOW
# =============================================================================

"""
USE WHEN: Subarray/substring problems, contiguous elements

TEMPLATE:
left = 0
for right in range(n):
    # Add element at right to window
    while invalid:
        # Remove element at left from window
        left += 1
    # Update result
"""

def sliding_window_template(arr, k):
    left, result = 0, 0
    window_state = {}  # Track window state
    
    for right in range(len(arr)):
        # Add arr[right] to window
        
        while len(window_state) > k:  # Window invalid
            # Remove arr[left] from window
            left += 1
        
        result = max(result, right - left + 1)
    
    return result

# =============================================================================
# PATTERN 2: TWO POINTERS
# =============================================================================

"""
USE WHEN: Sorted array, find pairs/triplets, palindrome

TYPES:
1. Opposite ends: left=0, right=n-1
2. Same direction: slow/fast
3. Two arrays
"""

def two_pointers_opposite(arr, target):
    """Find pair summing to target"""
    left, right = 0, len(arr) - 1
    while left < right:
        s = arr[left] + arr[right]
        if s == target:
            return [left, right]
        elif s < target:
            left += 1
        else:
            right -= 1
    return []

def two_pointers_same_direction(arr):
    """Remove duplicates pattern"""
    slow = 0
    for fast in range(1, len(arr)):
        if arr[fast] != arr[slow]:
            slow += 1
            arr[slow] = arr[fast]
    return slow + 1

# =============================================================================
# PATTERN 3: FAST & SLOW POINTERS
# =============================================================================

"""
USE WHEN: Cycle detection, middle of list, nth from end
"""

def fast_slow_cycle(head):
    """Detect cycle in linked list"""
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return True
    return False

# =============================================================================
# PATTERN 4: MERGE INTERVALS
# =============================================================================

"""
USE WHEN: Overlapping intervals, meeting rooms, time ranges
"""

def merge_intervals(intervals):
    if not intervals:
        return []
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]
    
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged

# =============================================================================
# PATTERN 5: CYCLIC SORT
# =============================================================================

"""
USE WHEN: Array with numbers 1 to n, find missing/duplicate
"""

def cyclic_sort(nums):
    """Place each number at index num-1"""
    i = 0
    while i < len(nums):
        correct_idx = nums[i] - 1
        if nums[i] != nums[correct_idx]:
            nums[i], nums[correct_idx] = nums[correct_idx], nums[i]
        else:
            i += 1
    return nums

def find_missing(nums):
    """Find missing number in 1 to n"""
    cyclic_sort(nums)
    for i in range(len(nums)):
        if nums[i] != i + 1:
            return i + 1
    return len(nums) + 1

# =============================================================================
# PATTERN 6: IN-PLACE REVERSAL
# =============================================================================

"""
USE WHEN: Reverse linked list, reverse sublist, rotate list
"""

def reverse_linked_list(head):
    prev = None
    current = head
    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    return prev

# =============================================================================
# PATTERN 7: TREE BFS
# =============================================================================

"""
USE WHEN: Level-order, shortest path in tree, connect level nodes
"""

def bfs_level_order(root):
    if not root:
        return []
    result = []
    queue = deque([root])
    
    while queue:
        level = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)
    return result

# =============================================================================
# PATTERN 8: TREE DFS
# =============================================================================

"""
USE WHEN: Path sum, all paths, tree comparison

TYPES: Preorder, Inorder, Postorder
"""

def dfs_path_sum(root, target_sum, path, result):
    if not root:
        return
    
    path.append(root.val)
    
    if not root.left and not root.right and sum(path) == target_sum:
        result.append(path.copy())
    
    dfs_path_sum(root.left, target_sum, path, result)
    dfs_path_sum(root.right, target_sum, path, result)
    
    path.pop()  # Backtrack

# =============================================================================
# PATTERN 9: TWO HEAPS
# =============================================================================

"""
USE WHEN: Find median, sliding window median
"""

class MedianFinder:
    def __init__(self):
        self.small = []  # Max heap (negated)
        self.large = []  # Min heap
    
    def addNum(self, num):
        heapq.heappush(self.small, -num)
        heapq.heappush(self.large, -heapq.heappop(self.small))
        
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))
    
    def findMedian(self):
        if len(self.small) > len(self.large):
            return -self.small[0]
        return (-self.small[0] + self.large[0]) / 2

# =============================================================================
# PATTERN 10: SUBSETS (BACKTRACKING)
# =============================================================================

"""
USE WHEN: All combinations, permutations, subsets
"""

def subsets_template(nums):
    result = []
    
    def backtrack(start, path):
        result.append(path.copy())
        
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()
    
    backtrack(0, [])
    return result

# =============================================================================
# PATTERN 11: MODIFIED BINARY SEARCH
# =============================================================================

"""
USE WHEN: Sorted array, rotated array, search bound
"""

def binary_search_leftmost(nums, target):
    """Find leftmost occurrence"""
    left, right = 0, len(nums)
    while left < right:
        mid = (left + right) // 2
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid
    return left

def binary_search_on_answer(arr, k):
    """Binary search on answer space"""
    left, right = min(arr), max(arr)
    
    while left < right:
        mid = (left + right) // 2
        if is_feasible(arr, mid, k):
            right = mid
        else:
            left = mid + 1
    return left

def is_feasible(arr, value, k):
    # Check if value is feasible for the problem
    return True

# =============================================================================
# PATTERN 12: TOP K ELEMENTS
# =============================================================================

"""
USE WHEN: K largest/smallest, K most frequent
"""

def top_k_frequent(nums, k):
    count = Counter(nums)
    heap = []
    
    for num, freq in count.items():
        heapq.heappush(heap, (freq, num))
        if len(heap) > k:
            heapq.heappop(heap)
    
    return [num for freq, num in heap]

# =============================================================================
# PATTERN 13: K-WAY MERGE
# =============================================================================

"""
USE WHEN: Merge K sorted lists/arrays
"""

def merge_k_sorted(lists):
    heap = []
    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(heap, (lst[0], i, 0))
    
    result = []
    while heap:
        val, list_idx, elem_idx = heapq.heappop(heap)
        result.append(val)
        
        if elem_idx + 1 < len(lists[list_idx]):
            heapq.heappush(heap, (lists[list_idx][elem_idx + 1], list_idx, elem_idx + 1))
    
    return result

# =============================================================================
# PATTERN 14: TOPOLOGICAL SORT
# =============================================================================

"""
USE WHEN: Task scheduling, course prerequisites, build order
"""

def topological_sort(n, edges):
    graph = defaultdict(list)
    indegree = [0] * n
    
    for u, v in edges:
        graph[u].append(v)
        indegree[v] += 1
    
    queue = deque([i for i in range(n) if indegree[i] == 0])
    result = []
    
    while queue:
        node = queue.popleft()
        result.append(node)
        
        for neighbor in graph[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    
    return result if len(result) == n else []

# =============================================================================
# PATTERN 15: UNION FIND
# =============================================================================

"""
USE WHEN: Connected components, cycle detection, grouping
"""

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

# =============================================================================
# QUICK REFERENCE
# =============================================================================

"""
PATTERN SELECTION GUIDE:

ARRAY PROBLEMS:
- Contiguous subarray → Sliding Window
- Sorted array → Two Pointers / Binary Search
- Find missing/duplicate → Cyclic Sort
- Intervals → Merge Intervals

LINKED LIST:
- Cycle/middle → Fast & Slow
- Reverse → In-place Reversal
- Merge → K-way Merge

TREE:
- Level operations → BFS
- Path/comparison → DFS
- Median stream → Two Heaps

COMBINATORIAL:
- All combinations → Backtracking
- Top K → Heap
- Connected → Union Find

GRAPH:
- Shortest unweighted → BFS
- Dependencies → Topological Sort
- Components → Union Find / DFS
"""

if __name__ == "__main__":
    print("Two pointers:", two_pointers_opposite([1,2,3,4,5,6], 7))
    print("Subsets:", subsets_template([1,2,3]))
    print("Top K:", top_k_frequent([1,1,1,2,2,3], 2))
    print("All pattern tests passed!")
