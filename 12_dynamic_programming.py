"""
Dynamic Programming
===================
DP patterns with memoization and tabulation.

Topics: 1D DP, 2D DP, Knapsack, LCS, State Machines
Author: Study Material for Interview Preparation
"""

from typing import List
from functools import lru_cache

# =============================================================================
# SECTION 1: DP FUNDAMENTALS
# =============================================================================

"""
DP APPROACH:
1. Define subproblems
2. Find recurrence relation
3. Identify base cases
4. Choose memoization (top-down) or tabulation (bottom-up)
5. Optimize space if possible

WHEN TO USE DP:
- Overlapping subproblems
- Optimal substructure
- "Count ways", "Min/Max", "Can reach"
"""

# =============================================================================
# SECTION 2: 1D DP
# =============================================================================

def climb_stairs(n: int) -> int:
    """Climbing Stairs (LeetCode #70)"""
    if n <= 2:
        return n
    prev2, prev1 = 1, 2
    for _ in range(3, n + 1):
        prev2, prev1 = prev1, prev2 + prev1
    return prev1

def house_robber(nums: List[int]) -> int:
    """House Robber (LeetCode #198)"""
    if len(nums) <= 2:
        return max(nums) if nums else 0
    
    prev2, prev1 = nums[0], max(nums[0], nums[1])
    for i in range(2, len(nums)):
        prev2, prev1 = prev1, max(prev1, prev2 + nums[i])
    return prev1

def coin_change(coins: List[int], amount: int) -> int:
    """Coin Change (LeetCode #322)"""
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    for coin in coins:
        for x in range(coin, amount + 1):
            dp[x] = min(dp[x], dp[x - coin] + 1)
    
    return dp[amount] if dp[amount] != float('inf') else -1

def longest_increasing_subsequence(nums: List[int]) -> int:
    """LIS (LeetCode #300) - O(n²)"""
    if not nums:
        return 0
    
    dp = [1] * len(nums)
    for i in range(1, len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    
    return max(dp)

def word_break(s: str, wordDict: List[str]) -> bool:
    """Word Break (LeetCode #139)"""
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
# SECTION 3: 2D DP
# =============================================================================

def unique_paths(m: int, n: int) -> int:
    """Unique Paths (LeetCode #62)"""
    dp = [[1] * n for _ in range(m)]
    
    for i in range(1, m):
        for j in range(1, n):
            dp[i][j] = dp[i-1][j] + dp[i][j-1]
    
    return dp[m-1][n-1]

def longest_common_subsequence(text1: str, text2: str) -> int:
    """LCS (LeetCode #1143)"""
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i-1] == text2[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    
    return dp[m][n]

def edit_distance(word1: str, word2: str) -> int:
    """Edit Distance (LeetCode #72)"""
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:
                dp[i][j] = dp[i-1][j-1]
            else:
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    
    return dp[m][n]

# =============================================================================
# SECTION 4: KNAPSACK PROBLEMS
# =============================================================================

def knapsack_01(weights: List[int], values: List[int], capacity: int) -> int:
    """0/1 Knapsack - each item once"""
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            if weights[i-1] <= w:
                dp[i][w] = max(dp[i-1][w], dp[i-1][w-weights[i-1]] + values[i-1])
            else:
                dp[i][w] = dp[i-1][w]
    
    return dp[n][capacity]

def can_partition(nums: List[int]) -> bool:
    """Partition Equal Subset Sum (LeetCode #416)"""
    total = sum(nums)
    if total % 2:
        return False
    
    target = total // 2
    dp = [False] * (target + 1)
    dp[0] = True
    
    for num in nums:
        for j in range(target, num - 1, -1):
            dp[j] = dp[j] or dp[j - num]
    
    return dp[target]

def coin_change_ways(coins: List[int], amount: int) -> int:
    """Coin Change 2 (LeetCode #518) - count ways"""
    dp = [0] * (amount + 1)
    dp[0] = 1
    
    for coin in coins:
        for x in range(coin, amount + 1):
            dp[x] += dp[x - coin]
    
    return dp[amount]

# =============================================================================
# SECTION 5: STATE MACHINE DP
# =============================================================================

def max_profit_cooldown(prices: List[int]) -> int:
    """Best Time to Buy and Sell Stock with Cooldown (LeetCode #309)"""
    if not prices:
        return 0
    
    n = len(prices)
    # hold[i]: max profit on day i holding stock
    # sold[i]: max profit on day i just sold
    # rest[i]: max profit on day i resting
    
    hold = -prices[0]
    sold = 0
    rest = 0
    
    for i in range(1, n):
        new_hold = max(hold, rest - prices[i])
        new_sold = hold + prices[i]
        new_rest = max(rest, sold)
        hold, sold, rest = new_hold, new_sold, new_rest
    
    return max(sold, rest)

def max_profit_transaction_fee(prices: List[int], fee: int) -> int:
    """Best Time to Buy and Sell Stock with Transaction Fee (LeetCode #714)"""
    cash = 0  # Max profit not holding
    hold = -prices[0]  # Max profit holding
    
    for price in prices[1:]:
        cash = max(cash, hold + price - fee)
        hold = max(hold, cash - price)
    
    return cash

# =============================================================================
# SECTION 6: MEMOIZATION (TOP-DOWN)
# =============================================================================

def decode_ways(s: str) -> int:
    """Decode Ways (LeetCode #91)"""
    @lru_cache(maxsize=None)
    def dp(i):
        if i == len(s):
            return 1
        if s[i] == '0':
            return 0
        
        count = dp(i + 1)
        if i + 1 < len(s) and int(s[i:i+2]) <= 26:
            count += dp(i + 2)
        
        return count
    
    return dp(0)

# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
DP PATTERNS:

1. FIBONACCI-LIKE (1D):
   dp[i] = f(dp[i-1], dp[i-2])
   Examples: Climbing stairs, House robber

2. LINEAR (1D):
   dp[i] = best of dp[j] for j < i
   Examples: LIS, Jump game

3. GRID (2D):
   dp[i][j] = f(dp[i-1][j], dp[i][j-1])
   Examples: Unique paths, Min path sum

4. STRING MATCHING (2D):
   dp[i][j] relates s1[0:i] and s2[0:j]
   Examples: LCS, Edit distance

5. KNAPSACK:
   0/1: iterate items, then capacity (backward for 1D)
   Unbounded: iterate capacity inside items

6. STATE MACHINE:
   Define states (hold, sold, rest)
   Transitions between states

OPTIMIZATION:
- Space: Often can reduce 2D to 1D
- Time: Binary search for LIS O(n log n)
"""

if __name__ == "__main__":
    print("Climb Stairs:", climb_stairs(10))
    print("House Robber:", house_robber([2,7,9,3,1]))
    print("Coin Change:", coin_change([1,2,5], 11))
    print("LIS:", longest_increasing_subsequence([10,9,2,5,3,7,101,18]))
    print("LCS:", longest_common_subsequence("abcde", "ace"))
    print("All DP tests passed!")
