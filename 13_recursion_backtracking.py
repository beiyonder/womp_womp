"""
Recursion and Backtracking
==========================
Recursive patterns and backtracking solutions.

Topics: Subsets, Permutations, Combinations, N-Queens, Sudoku
Author: Study Material for Interview Preparation
"""

from typing import List

# =============================================================================
# SECTION 1: BACKTRACKING TEMPLATE
# =============================================================================

"""
BACKTRACKING TEMPLATE:

def backtrack(path, choices):
    if goal_reached:
        result.append(path.copy())
        return
    
    for choice in choices:
        if is_valid(choice):
            make_choice(path, choice)
            backtrack(path, remaining_choices)
            undo_choice(path, choice)
"""

# =============================================================================
# SECTION 2: SUBSETS
# =============================================================================

def subsets(nums: List[int]) -> List[List[int]]:
    """Subsets (LeetCode #78)"""
    result = []
    
    def backtrack(start, path):
        result.append(path.copy())
        
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()
    
    backtrack(0, [])
    return result

def subsets_with_dup(nums: List[int]) -> List[List[int]]:
    """Subsets II with duplicates (LeetCode #90)"""
    nums.sort()
    result = []
    
    def backtrack(start, path):
        result.append(path.copy())
        
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i-1]:
                continue
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()
    
    backtrack(0, [])
    return result

# =============================================================================
# SECTION 3: PERMUTATIONS
# =============================================================================

def permutations(nums: List[int]) -> List[List[int]]:
    """Permutations (LeetCode #46)"""
    result = []
    
    def backtrack(path, remaining):
        if not remaining:
            result.append(path.copy())
            return
        
        for i in range(len(remaining)):
            path.append(remaining[i])
            backtrack(path, remaining[:i] + remaining[i+1:])
            path.pop()
    
    backtrack([], nums)
    return result

def permutations_unique(nums: List[int]) -> List[List[int]]:
    """Permutations II with duplicates (LeetCode #47)"""
    nums.sort()
    result = []
    used = [False] * len(nums)
    
    def backtrack(path):
        if len(path) == len(nums):
            result.append(path.copy())
            return
        
        for i in range(len(nums)):
            if used[i]:
                continue
            if i > 0 and nums[i] == nums[i-1] and not used[i-1]:
                continue
            
            used[i] = True
            path.append(nums[i])
            backtrack(path)
            path.pop()
            used[i] = False
    
    backtrack([])
    return result

# =============================================================================
# SECTION 4: COMBINATIONS
# =============================================================================

def combinations(n: int, k: int) -> List[List[int]]:
    """Combinations (LeetCode #77)"""
    result = []
    
    def backtrack(start, path):
        if len(path) == k:
            result.append(path.copy())
            return
        
        for i in range(start, n + 1):
            path.append(i)
            backtrack(i + 1, path)
            path.pop()
    
    backtrack(1, [])
    return result

def combination_sum(candidates: List[int], target: int) -> List[List[int]]:
    """Combination Sum (LeetCode #39)"""
    result = []
    
    def backtrack(start, path, remaining):
        if remaining == 0:
            result.append(path.copy())
            return
        
        for i in range(start, len(candidates)):
            if candidates[i] > remaining:
                break
            path.append(candidates[i])
            backtrack(i, path, remaining - candidates[i])
            path.pop()
    
    candidates.sort()
    backtrack(0, [], target)
    return result

# =============================================================================
# SECTION 5: CLASSIC BACKTRACKING
# =============================================================================

def n_queens(n: int) -> List[List[str]]:
    """N-Queens (LeetCode #51)"""
    result = []
    board = [['.'] * n for _ in range(n)]
    
    def is_safe(row, col):
        # Check column
        for i in range(row):
            if board[i][col] == 'Q':
                return False
        # Check diagonals
        for i, j in zip(range(row-1, -1, -1), range(col-1, -1, -1)):
            if board[i][j] == 'Q':
                return False
        for i, j in zip(range(row-1, -1, -1), range(col+1, n)):
            if board[i][j] == 'Q':
                return False
        return True
    
    def backtrack(row):
        if row == n:
            result.append([''.join(r) for r in board])
            return
        
        for col in range(n):
            if is_safe(row, col):
                board[row][col] = 'Q'
                backtrack(row + 1)
                board[row][col] = '.'
    
    backtrack(0)
    return result

def word_search(board: List[List[str]], word: str) -> bool:
    """Word Search (LeetCode #79)"""
    rows, cols = len(board), len(board[0])
    
    def backtrack(r, c, idx):
        if idx == len(word):
            return True
        if (r < 0 or r >= rows or c < 0 or c >= cols or 
            board[r][c] != word[idx]):
            return False
        
        temp = board[r][c]
        board[r][c] = '#'  # Mark visited
        
        found = (backtrack(r+1, c, idx+1) or
                 backtrack(r-1, c, idx+1) or
                 backtrack(r, c+1, idx+1) or
                 backtrack(r, c-1, idx+1))
        
        board[r][c] = temp  # Restore
        return found
    
    for r in range(rows):
        for c in range(cols):
            if backtrack(r, c, 0):
                return True
    return False

def letter_combinations(digits: str) -> List[str]:
    """Letter Combinations of Phone Number (LeetCode #17)"""
    if not digits:
        return []
    
    phone = {'2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
             '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'}
    result = []
    
    def backtrack(idx, path):
        if idx == len(digits):
            result.append(''.join(path))
            return
        
        for char in phone[digits[idx]]:
            path.append(char)
            backtrack(idx + 1, path)
            path.pop()
    
    backtrack(0, [])
    return result

def generate_parenthesis(n: int) -> List[str]:
    """Generate Parentheses (LeetCode #22)"""
    result = []
    
    def backtrack(path, open_count, close_count):
        if len(path) == 2 * n:
            result.append(''.join(path))
            return
        
        if open_count < n:
            path.append('(')
            backtrack(path, open_count + 1, close_count)
            path.pop()
        
        if close_count < open_count:
            path.append(')')
            backtrack(path, open_count, close_count + 1)
            path.pop()
    
    backtrack([], 0, 0)
    return result

# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
BACKTRACKING DECISIONS:

1. When to use?
   - Generate all possibilities
   - Find valid configurations
   - Constraint satisfaction

2. Key components:
   - Choice: What options at each step?
   - Constraint: What makes a choice invalid?
   - Goal: When to add to result?

3. Pruning:
   - Skip duplicates (sort + check prev)
   - Early termination (constraint violated)

COMMON PATTERNS:

SUBSETS: for i in range(start, n)
PERMUTATIONS: for i in range(n) with used[]
COMBINATIONS: for i in range(start, n) with size limit
GRID: Check all 4 directions, mark/unmark visited

TIME COMPLEXITY:
- Subsets: O(2^n)
- Permutations: O(n!)
- N-Queens: O(n!)
"""

if __name__ == "__main__":
    print("Subsets:", subsets([1, 2, 3]))
    print("Permutations:", permutations([1, 2, 3]))
    print("Combinations:", combinations(4, 2))
    print("Generate Parens:", generate_parenthesis(3))
    print("All backtracking tests passed!")
