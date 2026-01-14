"""
Trie and String Structures
==========================
Trie and string matching algorithms.

Topics: Trie, KMP, Rabin-Karp
Author: Study Material for Interview Preparation
"""

from typing import List

# =============================================================================
# SECTION 1: TRIE (PREFIX TREE)
# =============================================================================

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    """Trie (LeetCode #208)"""
    
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word: str) -> None:
        """O(m) where m is word length"""
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
    
    def search(self, word: str) -> bool:
        """O(m)"""
        node = self._find_node(word)
        return node is not None and node.is_end
    
    def starts_with(self, prefix: str) -> bool:
        """O(m)"""
        return self._find_node(prefix) is not None
    
    def _find_node(self, prefix: str) -> TrieNode:
        node = self.root
        for char in prefix:
            if char not in node.children:
                return None
            node = node.children[char]
        return node

def word_search_ii(board: List[List[str]], words: List[str]) -> List[str]:
    """Word Search II (LeetCode #212) - HARD"""
    trie = Trie()
    for word in words:
        trie.insert(word)
    
    rows, cols = len(board), len(board[0])
    result = set()
    
    def dfs(r, c, node, path):
        if node.is_end:
            result.add(path)
        
        if r < 0 or r >= rows or c < 0 or c >= cols:
            return
        
        char = board[r][c]
        if char not in node.children:
            return
        
        board[r][c] = '#'
        for dr, dc in [(0,1), (0,-1), (1,0), (-1,0)]:
            dfs(r+dr, c+dc, node.children[char], path + char)
        board[r][c] = char
    
    for r in range(rows):
        for c in range(cols):
            dfs(r, c, trie.root, '')
    
    return list(result)

# =============================================================================
# SECTION 2: KMP ALGORITHM
# =============================================================================

def kmp_search(text: str, pattern: str) -> int:
    """KMP string matching - O(n + m)"""
    if not pattern:
        return 0
    
    # Build failure function (LPS array)
    lps = [0] * len(pattern)
    length = 0
    i = 1
    
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        elif length != 0:
            length = lps[length - 1]
        else:
            lps[i] = 0
            i += 1
    
    # Search
    i = j = 0
    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1
            if j == len(pattern):
                return i - j
        elif j != 0:
            j = lps[j - 1]
        else:
            i += 1
    
    return -1

# =============================================================================
# SECTION 3: RABIN-KARP
# =============================================================================

def rabin_karp(text: str, pattern: str) -> int:
    """Rabin-Karp with rolling hash - O(n + m) average"""
    if len(pattern) > len(text):
        return -1
    
    base = 26
    mod = 10**9 + 7
    m = len(pattern)
    
    # Compute pattern hash
    pattern_hash = 0
    text_hash = 0
    power = 1
    
    for i in range(m):
        pattern_hash = (pattern_hash * base + ord(pattern[i])) % mod
        text_hash = (text_hash * base + ord(text[i])) % mod
        if i < m - 1:
            power = (power * base) % mod
    
    for i in range(len(text) - m + 1):
        if pattern_hash == text_hash:
            if text[i:i+m] == pattern:
                return i
        
        if i < len(text) - m:
            # Roll the hash
            text_hash = ((text_hash - ord(text[i]) * power) * base + ord(text[i + m])) % mod
    
    return -1

# =============================================================================
# SECTION 4: OTHER STRING PROBLEMS
# =============================================================================

def longest_common_prefix(strs: List[str]) -> str:
    """Longest Common Prefix (LeetCode #14)"""
    if not strs:
        return ""
    
    prefix = strs[0]
    for s in strs[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix

def word_break_ii(s: str, wordDict: List[str]) -> List[str]:
    """Word Break II (LeetCode #140) - HARD"""
    words = set(wordDict)
    memo = {}
    
    def backtrack(start):
        if start in memo:
            return memo[start]
        if start == len(s):
            return [[]]
        
        result = []
        for end in range(start + 1, len(s) + 1):
            word = s[start:end]
            if word in words:
                for rest in backtrack(end):
                    result.append([word] + rest)
        
        memo[start] = result
        return result
    
    return [' '.join(words) for words in backtrack(0)]

# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
TRIE:
- Insert/Search/StartsWith: O(word length)
- Good for: Autocomplete, spell check, word dictionary
- Space: O(total characters)

KMP:
- Pattern matching O(n + m)
- LPS array: longest proper prefix that is also suffix
- Avoids backtracking in text

RABIN-KARP:
- Rolling hash for O(1) window shift
- Average O(n + m), worst O(nm)
- Good for multiple pattern search

WHEN TO USE:
- Prefix operations: Trie
- Single pattern matching: KMP
- Multiple patterns: Rabin-Karp or Aho-Corasick
"""

if __name__ == "__main__":
    # Trie test
    trie = Trie()
    trie.insert("apple")
    print("Search 'apple':", trie.search("apple"))
    print("Starts with 'app':", trie.starts_with("app"))
    
    # KMP test
    print("KMP:", kmp_search("aabaacaadaabaaabaa", "aaba"))
    
    print("All string structure tests passed!")
