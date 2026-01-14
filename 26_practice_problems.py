"""
Practice Problems
=================
Curated medium-hard problems with solutions.

Topics: Grouped by Pattern with LeetCode References
Author: Study Material for Interview Preparation
"""

from typing import List, Optional
from collections import defaultdict, deque, Counter
import heapq

# =============================================================================
# ARRAYS & HASHING
# =============================================================================

"""
Problem 1: Product of Array Except Self (LeetCode #238) - Medium
Given array nums, return array where answer[i] = product of all elements except nums[i]
without using division.
"""
def product_except_self(nums: List[int]) -> List[int]:
    n = len(nums)
    result = [1] * n
    
    # Left products
    left = 1
    for i in range(n):
        result[i] = left
        left *= nums[i]
    
    # Right products
    right = 1
    for i in range(n - 1, -1, -1):
        result[i] *= right
        right *= nums[i]
    
    return result

"""
Problem 2: Longest Consecutive Sequence (LeetCode #128) - Medium
Find length of longest consecutive elements sequence in O(n).
"""
def longest_consecutive(nums: List[int]) -> int:
    num_set = set(nums)
    max_length = 0
    
    for num in num_set:
        if num - 1 not in num_set:  # Start of sequence
            length = 1
            while num + length in num_set:
                length += 1
            max_length = max(max_length, length)
    
    return max_length

# =============================================================================
# TWO POINTERS
# =============================================================================

"""
Problem 3: Trapping Rain Water (LeetCode #42) - Hard
Calculate how much rain water can be trapped.
"""
def trap_water(height: List[int]) -> int:
    left, right = 0, len(height) - 1
    left_max = right_max = 0
    water = 0
    
    while left < right:
        if height[left] < height[right]:
            if height[left] >= left_max:
                left_max = height[left]
            else:
                water += left_max - height[left]
            left += 1
        else:
            if height[right] >= right_max:
                right_max = height[right]
            else:
                water += right_max - height[right]
            right -= 1
    
    return water

# =============================================================================
# SLIDING WINDOW
# =============================================================================

"""
Problem 4: Minimum Window Substring (LeetCode #76) - Hard
Find minimum window in s containing all characters of t.
"""
def min_window(s: str, t: str) -> str:
    if not s or not t:
        return ""
    
    required = Counter(t)
    window = defaultdict(int)
    formed = 0
    
    left = 0
    min_len = float('inf')
    result = ""
    
    for right in range(len(s)):
        window[s[right]] += 1
        if s[right] in required and window[s[right]] == required[s[right]]:
            formed += 1
        
        while formed == len(required):
            if right - left + 1 < min_len:
                min_len = right - left + 1
                result = s[left:right+1]
            
            window[s[left]] -= 1
            if s[left] in required and window[s[left]] < required[s[left]]:
                formed -= 1
            left += 1
    
    return result

# =============================================================================
# LINKED LIST
# =============================================================================

"""
Problem 5: Merge K Sorted Lists (LeetCode #23) - Hard
"""
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def merge_k_lists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    heap = []
    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(heap, (lst.val, i, lst))
    
    dummy = ListNode(0)
    current = dummy
    
    while heap:
        val, i, node = heapq.heappop(heap)
        current.next = node
        current = current.next
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    
    return dummy.next

# =============================================================================
# TREES
# =============================================================================

"""
Problem 6: Binary Tree Maximum Path Sum (LeetCode #124) - Hard
Find max path sum where path can start and end at any node.
"""
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def max_path_sum(root: Optional[TreeNode]) -> int:
    result = [float('-inf')]
    
    def dfs(node):
        if not node:
            return 0
        
        left = max(dfs(node.left), 0)
        right = max(dfs(node.right), 0)
        
        result[0] = max(result[0], node.val + left + right)
        return node.val + max(left, right)
    
    dfs(root)
    return result[0]

"""
Problem 7: Serialize and Deserialize Binary Tree (LeetCode #297) - Hard
"""
def serialize(root):
    if not root:
        return "null"
    return f"{root.val},{serialize(root.left)},{serialize(root.right)}"

def deserialize(data):
    values = iter(data.split(','))
    
    def build():
        val = next(values)
        if val == "null":
            return None
        node = TreeNode(int(val))
        node.left = build()
        node.right = build()
        return node
    
    return build()

# =============================================================================
# DYNAMIC PROGRAMMING
# =============================================================================

"""
Problem 8: Longest Increasing Subsequence (LeetCode #300) - Medium
O(n log n) solution using binary search.
"""
def length_of_lis(nums: List[int]) -> int:
    from bisect import bisect_left
    
    dp = []
    for num in nums:
        pos = bisect_left(dp, num)
        if pos == len(dp):
            dp.append(num)
        else:
            dp[pos] = num
    return len(dp)

"""
Problem 9: Coin Change (LeetCode #322) - Medium
Minimum coins needed to make amount.
"""
def coin_change(coins: List[int], amount: int) -> int:
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    for coin in coins:
        for x in range(coin, amount + 1):
            dp[x] = min(dp[x], dp[x - coin] + 1)
    
    return dp[amount] if dp[amount] != float('inf') else -1

"""
Problem 10: Word Break (LeetCode #139) - Medium
"""
def word_break(s: str, wordDict: List[str]) -> bool:
    words = set(wordDict)
    dp = [False] * (len(s) + 1)
    dp[0] = True
    
    for i in range(1, len(s) + 1):
        for j in range(i):
            if dp[j] and s[j:i] in words:
                dp[i] = True
                break
    
    return dp[len(s)]

# =============================================================================
# GRAPHS
# =============================================================================

"""
Problem 11: Course Schedule II (LeetCode #210) - Medium
Return order to finish all courses (topological sort).
"""
def find_order(numCourses: int, prerequisites: List[List[int]]) -> List[int]:
    graph = defaultdict(list)
    indegree = [0] * numCourses
    
    for course, prereq in prerequisites:
        graph[prereq].append(course)
        indegree[course] += 1
    
    queue = deque([i for i in range(numCourses) if indegree[i] == 0])
    order = []
    
    while queue:
        node = queue.popleft()
        order.append(node)
        
        for neighbor in graph[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    
    return order if len(order) == numCourses else []

"""
Problem 12: Word Ladder (LeetCode #127) - Hard
Shortest transformation sequence from beginWord to endWord.
"""
def ladder_length(beginWord: str, endWord: str, wordList: List[str]) -> int:
    word_set = set(wordList)
    if endWord not in word_set:
        return 0
    
    queue = deque([(beginWord, 1)])
    visited = {beginWord}
    
    while queue:
        word, length = queue.popleft()
        
        for i in range(len(word)):
            for c in 'abcdefghijklmnopqrstuvwxyz':
                new_word = word[:i] + c + word[i+1:]
                
                if new_word == endWord:
                    return length + 1
                
                if new_word in word_set and new_word not in visited:
                    visited.add(new_word)
                    queue.append((new_word, length + 1))
    
    return 0

# =============================================================================
# BACKTRACKING
# =============================================================================

"""
Problem 13: N-Queens (LeetCode #51) - Hard
"""
def solve_n_queens(n: int) -> List[List[str]]:
    result = []
    board = [['.'] * n for _ in range(n)]
    cols = set()
    diag1 = set()  # row - col
    diag2 = set()  # row + col
    
    def backtrack(row):
        if row == n:
            result.append([''.join(r) for r in board])
            return
        
        for col in range(n):
            if col in cols or row - col in diag1 or row + col in diag2:
                continue
            
            board[row][col] = 'Q'
            cols.add(col)
            diag1.add(row - col)
            diag2.add(row + col)
            
            backtrack(row + 1)
            
            board[row][col] = '.'
            cols.remove(col)
            diag1.remove(row - col)
            diag2.remove(row + col)
    
    backtrack(0)
    return result

"""
Problem 14: Palindrome Partitioning (LeetCode #131) - Medium
"""
def partition_palindrome(s: str) -> List[List[str]]:
    result = []
    
    def is_palindrome(sub):
        return sub == sub[::-1]
    
    def backtrack(start, path):
        if start == len(s):
            result.append(path.copy())
            return
        
        for end in range(start + 1, len(s) + 1):
            if is_palindrome(s[start:end]):
                path.append(s[start:end])
                backtrack(end, path)
                path.pop()
    
    backtrack(0, [])
    return result

# =============================================================================
# HEAP / PRIORITY QUEUE
# =============================================================================

"""
Problem 15: Find Median from Data Stream (LeetCode #295) - Hard
"""
class MedianFinder:
    def __init__(self):
        self.small = []  # Max heap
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
# STUDY PLAN
# =============================================================================

"""
RECOMMENDED STUDY ORDER:

Week 1: Arrays & Strings
- Two Sum, Valid Anagram, Group Anagrams
- Two pointers: 3Sum, Container With Most Water
- Sliding window: Longest Substring Without Repeating

Week 2: Linked Lists & Stacks
- Reverse Linked List, Merge Two Lists
- Valid Parentheses, Daily Temperatures
- LRU Cache

Week 3: Trees & Graphs
- Binary tree traversals, Max Depth
- BST validation, LCA
- BFS/DFS, Course Schedule

Week 4: Dynamic Programming
- Climbing Stairs, House Robber
- Coin Change, Longest Increasing Subsequence
- Edit Distance, Word Break

Week 5: Advanced
- Heap problems: Top K, Median
- Backtracking: Permutations, N-Queens
- Trie, Union-Find, Segment Tree

DAILY PRACTICE:
- 2-3 problems per day
- Review patterns, not just solutions
- Time yourself (45 min per problem)
"""

if __name__ == "__main__":
    print("Product Except Self:", product_except_self([1,2,3,4]))
    print("Longest Consecutive:", longest_consecutive([100,4,200,1,3,2]))
    print("Trap Water:", trap_water([0,1,0,2,1,0,1,3,2,1,2,1]))
    print("LIS:", length_of_lis([10,9,2,5,3,7,101,18]))
    print("Coin Change:", coin_change([1,2,5], 11))
    print("\nAll practice problems tested!")
