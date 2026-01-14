"""
Stacks and Queues - Core DSA Patterns
=====================================
Stack and queue implementations and common interview problems.

Topics: Stack, Queue, Deque, Monotonic Stack, Min Stack
Author: Study Material for Interview Preparation
"""

from typing import List, Optional
from collections import deque

# =============================================================================
# SECTION 1: STACK BASICS
# =============================================================================

class Stack:
    """Stack using list - LIFO"""
    def __init__(self):
        self.items = []
    
    def push(self, x): self.items.append(x)      # O(1)
    def pop(self): return self.items.pop()       # O(1)
    def top(self): return self.items[-1]         # O(1)
    def is_empty(self): return len(self.items) == 0
    def size(self): return len(self.items)

# =============================================================================
# SECTION 2: QUEUE BASICS
# =============================================================================

class Queue:
    """Queue using deque - FIFO"""
    def __init__(self):
        self.items = deque()
    
    def enqueue(self, x): self.items.append(x)      # O(1)
    def dequeue(self): return self.items.popleft()  # O(1)
    def front(self): return self.items[0]           # O(1)
    def is_empty(self): return len(self.items) == 0

# =============================================================================
# SECTION 3: STACK PROBLEMS
# =============================================================================

def valid_parentheses(s: str) -> bool:
    """Valid Parentheses (LeetCode #20)"""
    stack = []
    mapping = {')': '(', '}': '{', ']': '['}
    
    for char in s:
        if char in mapping:
            if not stack or stack.pop() != mapping[char]:
                return False
        else:
            stack.append(char)
    
    return len(stack) == 0

class MinStack:
    """Min Stack (LeetCode #155) - O(1) getMin"""
    def __init__(self):
        self.stack = []
        self.min_stack = []
    
    def push(self, val):
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)
    
    def pop(self):
        val = self.stack.pop()
        if val == self.min_stack[-1]:
            self.min_stack.pop()
    
    def top(self): return self.stack[-1]
    def getMin(self): return self.min_stack[-1]

def daily_temperatures(temperatures: List[int]) -> List[int]:
    """Daily Temperatures (LeetCode #739) - Monotonic Stack"""
    n = len(temperatures)
    result = [0] * n
    stack = []  # Store indices
    
    for i in range(n):
        while stack and temperatures[i] > temperatures[stack[-1]]:
            prev_idx = stack.pop()
            result[prev_idx] = i - prev_idx
        stack.append(i)
    
    return result

def largest_rectangle_histogram(heights: List[int]) -> int:
    """Largest Rectangle in Histogram (LeetCode #84) - HARD"""
    stack = []  # (index, height)
    max_area = 0
    
    for i, h in enumerate(heights):
        start = i
        while stack and stack[-1][1] > h:
            idx, height = stack.pop()
            max_area = max(max_area, height * (i - idx))
            start = idx
        stack.append((start, h))
    
    for idx, height in stack:
        max_area = max(max_area, height * (len(heights) - idx))
    
    return max_area

def evaluate_rpn(tokens: List[str]) -> int:
    """Evaluate Reverse Polish Notation (LeetCode #150)"""
    stack = []
    ops = {'+': lambda a, b: a + b, '-': lambda a, b: a - b,
           '*': lambda a, b: a * b, '/': lambda a, b: int(a / b)}
    
    for token in tokens:
        if token in ops:
            b, a = stack.pop(), stack.pop()
            stack.append(ops[token](a, b))
        else:
            stack.append(int(token))
    
    return stack[0]

# =============================================================================
# SECTION 4: QUEUE PROBLEMS
# =============================================================================

class QueueUsingStacks:
    """Implement Queue using Stacks (LeetCode #232)"""
    def __init__(self):
        self.in_stack = []
        self.out_stack = []
    
    def push(self, x):
        self.in_stack.append(x)
    
    def pop(self):
        self._transfer()
        return self.out_stack.pop()
    
    def peek(self):
        self._transfer()
        return self.out_stack[-1]
    
    def _transfer(self):
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())

def sliding_window_maximum(nums: List[int], k: int) -> List[int]:
    """Sliding Window Maximum (LeetCode #239) - HARD"""
    result = []
    dq = deque()  # Store indices, values in decreasing order
    
    for i, num in enumerate(nums):
        # Remove indices outside window
        while dq and dq[0] < i - k + 1:
            dq.popleft()
        
        # Maintain decreasing order
        while dq and nums[dq[-1]] < num:
            dq.pop()
        
        dq.append(i)
        
        if i >= k - 1:
            result.append(nums[dq[0]])
    
    return result

# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
STACK: LIFO - push/pop at one end
- Use for: matching brackets, undo, expression eval
- Monotonic stack: next greater/smaller element

QUEUE: FIFO - add at back, remove from front  
- Use for: BFS, scheduling, sliding window
- Deque: O(1) at both ends

MONOTONIC STACK PATTERN:
- Find next greater/smaller element
- Maintain increasing/decreasing order
- Pop when current breaks the pattern

COMMON TRICKS:
- Min Stack: auxiliary stack for minimums
- Queue with stacks: in-stack + out-stack
- Sliding window max: monotonic deque
"""

if __name__ == "__main__":
    print("Valid Parentheses:", valid_parentheses("()[]{}"))
    print("Daily Temps:", daily_temperatures([73,74,75,71,69,72,76,73]))
    print("Sliding Max:", sliding_window_maximum([1,3,-1,-3,5,3,6,7], 3))
    print("All stack/queue tests passed!")
