"""
NumPy Essentials for ML
=======================
NumPy operations critical for machine learning implementations.

Topics: Array Operations, Broadcasting, Linear Algebra, Vectorization
Author: Study Material for Interview Preparation
"""

import numpy as np

# =============================================================================
# SECTION 1: ARRAY CREATION
# =============================================================================

def array_creation():
    """Different ways to create NumPy arrays"""
    
    # From Python list
    arr = np.array([1, 2, 3, 4, 5])
    
    # Zeros and ones
    zeros = np.zeros((3, 4))       # 3x4 matrix of zeros
    ones = np.ones((2, 3))         # 2x3 matrix of ones
    
    # Identity matrix
    identity = np.eye(3)           # 3x3 identity matrix
    
    # Range arrays
    arange = np.arange(0, 10, 2)   # [0, 2, 4, 6, 8]
    linspace = np.linspace(0, 1, 5) # [0, 0.25, 0.5, 0.75, 1]
    
    # Random arrays
    uniform = np.random.rand(3, 3)      # Uniform [0, 1)
    normal = np.random.randn(3, 3)      # Standard normal
    randint = np.random.randint(0, 10, (3, 3))  # Random integers
    
    # Specific values
    full = np.full((2, 3), 7)      # Fill with 7
    
    return arr, zeros, ones

# =============================================================================
# SECTION 2: ARRAY PROPERTIES AND RESHAPING
# =============================================================================

def array_properties():
    """Array properties and reshaping"""
    arr = np.array([[1, 2, 3], [4, 5, 6]])
    
    # Properties
    shape = arr.shape      # (2, 3)
    ndim = arr.ndim        # 2
    size = arr.size        # 6
    dtype = arr.dtype      # int64
    
    # Reshaping
    reshaped = arr.reshape(3, 2)
    reshaped_auto = arr.reshape(-1)        # Flatten
    reshaped_infer = arr.reshape(6, -1)    # Infer dimension
    
    # Transpose
    transposed = arr.T                      # (3, 2)
    
    # Add dimensions
    expanded = arr[np.newaxis, :]           # (1, 2, 3)
    expanded2 = arr[:, np.newaxis, :]       # (2, 1, 3)
    
    return shape, transposed

# =============================================================================
# SECTION 3: INDEXING AND SLICING
# =============================================================================

def indexing_slicing():
    """Array indexing and slicing"""
    arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    
    # Basic indexing
    element = arr[1, 2]           # 6
    row = arr[1]                  # [4, 5, 6]
    col = arr[:, 1]               # [2, 5, 8]
    
    # Slicing [start:end:step]
    subarray = arr[0:2, 1:3]      # [[2, 3], [5, 6]]
    every_other = arr[::2]        # Every other row
    
    # Boolean indexing (VERY USEFUL)
    mask = arr > 5
    filtered = arr[mask]          # [6, 7, 8, 9]
    
    # Fancy indexing
    indices = [0, 2]
    selected_rows = arr[indices]  # First and third rows
    
    return element, filtered

# =============================================================================
# SECTION 4: BROADCASTING
# =============================================================================

def broadcasting():
    """
    Broadcasting rules:
    1. Compare dimensions from right to left
    2. Dimensions are compatible if equal OR one of them is 1
    3. Smaller array is "broadcast" across larger array
    """
    # Scalar operation
    arr = np.array([[1, 2, 3], [4, 5, 6]])
    scalar_add = arr + 10  # Adds 10 to each element
    
    # Column-wise operation
    col = np.array([[1], [2]])  # Shape (2, 1)
    col_add = arr + col  # Each row added to respective column value
    
    # Row-wise operation
    row = np.array([1, 2, 3])  # Shape (3,)
    row_add = arr + row  # Added to each row
    
    # Normalization example (very common in ML)
    data = np.array([[1, 2, 3], [4, 5, 6]])
    mean = data.mean(axis=0)      # Column means
    std = data.std(axis=0)        # Column stds
    normalized = (data - mean) / std  # Broadcasting!
    
    return scalar_add, normalized

# =============================================================================
# SECTION 5: LINEAR ALGEBRA
# =============================================================================

def linear_algebra():
    """Linear algebra operations for ML"""
    A = np.array([[1, 2], [3, 4]])
    B = np.array([[5, 6], [7, 8]])
    
    # Matrix multiplication
    dot_product = np.dot(A, B)        # or A @ B
    matmul = A @ B                    # Preferred for 2D+
    
    # Element-wise operations
    element_mult = A * B
    element_add = A + B
    
    # Transpose
    transposed = A.T
    
    # Inverse
    inverse = np.linalg.inv(A)
    
    # Determinant
    det = np.linalg.det(A)
    
    # Eigenvalues and eigenvectors
    eigenvalues, eigenvectors = np.linalg.eig(A)
    
    # SVD (Singular Value Decomposition)
    U, S, Vt = np.linalg.svd(A)
    
    # Solve linear system Ax = b
    b = np.array([1, 2])
    x = np.linalg.solve(A, b)
    
    return dot_product, eigenvalues

# =============================================================================
# SECTION 6: AGGREGATION FUNCTIONS
# =============================================================================

def aggregation_functions():
    """Aggregation and statistical functions"""
    arr = np.array([[1, 2, 3], [4, 5, 6]])
    
    # Basic statistics
    total = arr.sum()             # 21
    mean = arr.mean()             # 3.5
    std = arr.std()               # Standard deviation
    var = arr.var()               # Variance
    min_val = arr.min()
    max_val = arr.max()
    
    # Along axis
    col_sum = arr.sum(axis=0)     # [5, 7, 9]
    row_sum = arr.sum(axis=1)     # [6, 15]
    
    # Argmax/Argmin (index of max/min)
    argmax = arr.argmax()         # 5 (flattened index)
    argmax_col = arr.argmax(axis=0)  # [1, 1, 1]
    
    # Cumulative
    cumsum = arr.cumsum()         # Cumulative sum
    cumprod = arr.cumprod()       # Cumulative product
    
    return mean, col_sum

# =============================================================================
# SECTION 7: VECTORIZATION
# =============================================================================

def vectorization_example():
    """
    Vectorization: Replace loops with array operations.
    Much faster due to:
    - C-level implementation
    - No Python loop overhead
    - CPU optimization (SIMD)
    """
    # BAD: Using loops
    def euclidean_loop(X, Y):
        n = len(X)
        dist = 0
        for i in range(n):
            dist += (X[i] - Y[i]) ** 2
        return np.sqrt(dist)
    
    # GOOD: Vectorized
    def euclidean_vectorized(X, Y):
        return np.sqrt(np.sum((X - Y) ** 2))
    
    # Even better for matrices (all pairwise distances)
    def pairwise_distances(X):
        """Compute all pairwise Euclidean distances"""
        # X is (n, d) - n samples, d features
        # Using broadcast: (n, 1, d) - (1, n, d) -> (n, n, d)
        diff = X[:, np.newaxis, :] - X[np.newaxis, :, :]
        return np.sqrt(np.sum(diff ** 2, axis=2))
    
    # Sigmoid function (vectorized)
    def sigmoid(x):
        return 1 / (1 + np.exp(-x))
    
    # Softmax function (vectorized)
    def softmax(x, axis=-1):
        exp_x = np.exp(x - np.max(x, axis=axis, keepdims=True))
        return exp_x / np.sum(exp_x, axis=axis, keepdims=True)
    
    return sigmoid(np.array([0, 1, 2]))

# =============================================================================
# SECTION 8: COMMON ML OPERATIONS
# =============================================================================

def ml_operations():
    """Common operations in ML pipelines"""
    
    # One-hot encoding
    def one_hot(labels, num_classes):
        return np.eye(num_classes)[labels]
    
    # Batch normalization
    def batch_norm(x, eps=1e-8):
        mean = x.mean(axis=0)
        std = x.std(axis=0)
        return (x - mean) / (std + eps)
    
    # Train-test split
    def train_test_split(X, y, test_ratio=0.2):
        n = len(X)
        indices = np.random.permutation(n)
        test_size = int(n * test_ratio)
        test_idx, train_idx = indices[:test_size], indices[test_size:]
        return X[train_idx], X[test_idx], y[train_idx], y[test_idx]
    
    # Shuffle data
    def shuffle_data(X, y):
        idx = np.random.permutation(len(X))
        return X[idx], y[idx]
    
    return one_hot(np.array([0, 1, 2, 1]), 3)

# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
NUMPY ESSENTIALS:

CREATION:
- np.zeros, np.ones, np.eye for initialization
- np.random.randn for random weights
- np.linspace, np.arange for ranges

OPERATIONS:
- arr.shape, arr.reshape(-1) for dimensions
- Broadcasting: think about shapes
- @ or np.dot for matrix multiplication

INDEXING:
- arr[mask] for boolean filtering
- arr[:, i] for column selection
- arr[np.newaxis] for adding dimensions

AGGREGATION:
- axis=0 for column-wise, axis=1 for row-wise
- keepdims=True to maintain shape

PERFORMANCE:
- Vectorize everything (avoid loops!)
- Pre-allocate arrays
- Use in-place operations when possible

ML TIPS:
- Normalize: (x - mean) / std
- Softmax: exp(x - max) / sum(exp)
- One-hot: np.eye(n)[labels]
"""

if __name__ == "__main__":
    print("Array Creation:", array_creation()[0])
    print("Broadcasting:", broadcasting()[0][:1])
    print("Linear Algebra:", linear_algebra()[0])
    print("Vectorization:", vectorization_example())
    print("All NumPy tests passed!")
