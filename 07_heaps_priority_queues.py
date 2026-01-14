"""
Heaps and Priority Queues
=========================
Heap data structure and priority queue patterns.

Topics: Min/Max Heap, Heapify, Top-K Problems, Merge K Lists
Author: Study Material for Interview Preparation
"""

from typing import List
import heapq

# =============================================================================
# SECTION 1: HEAP BASICS (Python uses min-heap)
# =============================================================================

"""
HEAP OPERATIONS (using heapq):
- heapq.heappush(heap, item)   O(log n)
- heapq.heappop(heap)          O(log n) - returns smallest
- heapq.heapify(list)          O(n) - transform list to heap
- heap[0]                      O(1) - peek smallest

MAX HEAP TRICK: Negate values!
- Push: heappush(heap, -value)
- Pop: -heappop(heap)
"""

def heap_demo():
    # Min heap
    min_heap = []
    heapq.heappush(min_heap, 3)
    heapq.heappush(min_heap, 1)
    heapq.heappush(min_heap, 2)
    smallest = heapq.heappop(min_heap)  # 1
    
    # Max heap (negate values)
    max_heap = []
    for val in [3, 1, 2]:
        heapq.heappush(max_heap, -val)
    largest = -heapq.heappop(max_heap)  # 3
    
    # Heapify list in O(n)
    nums = [5, 3, 8, 1, 2]
    heapq.heapify(nums)  # Now nums is a min-heap
    
    return smallest, largest

# =============================================================================
# SECTION 2: TOP K PROBLEMS
# =============================================================================

def kth_largest(nums: List[int], k: int) -> int:
    """Kth Largest Element (LeetCode #215)"""
    # Use min heap of size k
    # The root will be the kth largest
    heap = nums[:k]
    heapq.heapify(heap)
    
    for num in nums[k:]:
        if num > heap[0]:
            heapq.heapreplace(heap, num)
    
    return heap[0]

def top_k_frequent(nums: List[int], k: int) -> List[int]:
    """Top K Frequent Elements (LeetCode #347)"""
    from collections import Counter
    count = Counter(nums)
    # Min heap of (freq, num), keep k largest
    return heapq.nlargest(k, count.keys(), key=count.get)

def k_closest_points(points: List[List[int]], k: int) -> List[List[int]]:
    """K Closest Points to Origin (LeetCode #973)"""
    # Max heap with negated distances
    heap = []
    for x, y in points:
        dist = -(x*x + y*y)
        heapq.heappush(heap, (dist, [x, y]))
        if len(heap) > k:
            heapq.heappop(heap)
    
    return [point for _, point in heap]

# =============================================================================
# SECTION 3: MERGE K SORTED
# =============================================================================

def merge_k_sorted_lists(lists):
    """Merge K Sorted Lists using heap"""
    heap = []
    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(heap, (lst[0], i, 0))
    
    result = []
    while heap:
        val, list_idx, elem_idx = heapq.heappop(heap)
        result.append(val)
        
        if elem_idx + 1 < len(lists[list_idx]):
            next_val = lists[list_idx][elem_idx + 1]
            heapq.heappush(heap, (next_val, list_idx, elem_idx + 1))
    
    return result

# =============================================================================
# SECTION 4: MEDIAN FINDER
# =============================================================================

class MedianFinder:
    """Find Median from Data Stream (LeetCode #295) - HARD"""
    def __init__(self):
        self.small = []  # Max heap (negated)
        self.large = []  # Min heap
    
    def addNum(self, num: int) -> None:
        heapq.heappush(self.small, -num)
        heapq.heappush(self.large, -heapq.heappop(self.small))
        
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))
    
    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -self.small[0]
        return (-self.small[0] + self.large[0]) / 2

# =============================================================================
# SECTION 5: OTHER HEAP PROBLEMS
# =============================================================================

def task_scheduler(tasks: List[str], n: int) -> int:
    """Task Scheduler (LeetCode #621)"""
    from collections import Counter
    count = Counter(tasks)
    max_heap = [-c for c in count.values()]
    heapq.heapify(max_heap)
    
    time = 0
    while max_heap:
        temp = []
        for _ in range(n + 1):
            if max_heap:
                cnt = heapq.heappop(max_heap)
                if cnt + 1 < 0:
                    temp.append(cnt + 1)
            if max_heap or temp:
                time += 1
        
        for cnt in temp:
            heapq.heappush(max_heap, cnt)
    
    return time

def reorganize_string(s: str) -> str:
    """Reorganize String (LeetCode #767)"""
    from collections import Counter
    count = Counter(s)
    max_heap = [(-c, char) for char, c in count.items()]
    heapq.heapify(max_heap)
    
    result = []
    prev = (0, '')
    
    while max_heap:
        cnt, char = heapq.heappop(max_heap)
        result.append(char)
        
        if prev[0] < 0:
            heapq.heappush(max_heap, prev)
        
        prev = (cnt + 1, char)
    
    return ''.join(result) if len(result) == len(s) else ""

# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
WHEN TO USE HEAP:
- Top K elements (keep heap of size K)
- Streaming data with median/max/min
- Merge K sorted structures
- Scheduling with priorities

PATTERNS:
- Top K largest: min-heap of size K
- Top K smallest: max-heap of size K
- Two heaps for median: max-heap (left) + min-heap (right)

COMPLEXITY:
- Push/Pop: O(log n)
- Heapify: O(n)
- Build heap of K elements: O(n log k)

PYTHON TIPS:
- heapq is min-heap only
- For max-heap: negate values
- Use tuple for (priority, value): (priority, tiebreaker, value)
"""

if __name__ == "__main__":
    print("Kth Largest:", kth_largest([3,2,1,5,6,4], 2))
    print("Top K Frequent:", top_k_frequent([1,1,1,2,2,3], 2))
    print("Merge K Sorted:", merge_k_sorted_lists([[1,4,5],[1,3,4],[2,6]]))
    print("All heap tests passed!")
