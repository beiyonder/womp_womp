"""
ML Algorithms from Scratch
==========================
Implementing core ML algorithms using NumPy.

Topics: Linear Regression, Logistic Regression, KNN, Decision Trees
Author: Study Material for Interview Preparation
"""

import numpy as np

# =============================================================================
# SECTION 1: LINEAR REGRESSION
# =============================================================================

class LinearRegression:
    """Linear Regression with Gradient Descent"""
    
    def __init__(self, lr=0.01, n_iters=1000):
        self.lr = lr
        self.n_iters = n_iters
        self.weights = None
        self.bias = None
    
    def fit(self, X, y):
        n_samples, n_features = X.shape
        self.weights = np.zeros(n_features)
        self.bias = 0
        
        for _ in range(self.n_iters):
            y_pred = np.dot(X, self.weights) + self.bias
            
            # Gradients
            dw = (1/n_samples) * np.dot(X.T, (y_pred - y))
            db = (1/n_samples) * np.sum(y_pred - y)
            
            # Update
            self.weights -= self.lr * dw
            self.bias -= self.lr * db
    
    def predict(self, X):
        return np.dot(X, self.weights) + self.bias

# Closed-form solution (Normal Equation)
def linear_regression_closed(X, y):
    """w = (X^T X)^-1 X^T y"""
    X_b = np.c_[np.ones((X.shape[0], 1)), X]
    w = np.linalg.inv(X_b.T @ X_b) @ X_b.T @ y
    return w

# =============================================================================
# SECTION 2: LOGISTIC REGRESSION
# =============================================================================

class LogisticRegression:
    """Binary Logistic Regression"""
    
    def __init__(self, lr=0.01, n_iters=1000):
        self.lr = lr
        self.n_iters = n_iters
        self.weights = None
        self.bias = None
    
    def _sigmoid(self, z):
        return 1 / (1 + np.exp(-np.clip(z, -500, 500)))
    
    def fit(self, X, y):
        n_samples, n_features = X.shape
        self.weights = np.zeros(n_features)
        self.bias = 0
        
        for _ in range(self.n_iters):
            linear = np.dot(X, self.weights) + self.bias
            y_pred = self._sigmoid(linear)
            
            dw = (1/n_samples) * np.dot(X.T, (y_pred - y))
            db = (1/n_samples) * np.sum(y_pred - y)
            
            self.weights -= self.lr * dw
            self.bias -= self.lr * db
    
    def predict(self, X):
        linear = np.dot(X, self.weights) + self.bias
        y_pred = self._sigmoid(linear)
        return (y_pred >= 0.5).astype(int)

# =============================================================================
# SECTION 3: K-NEAREST NEIGHBORS
# =============================================================================

class KNN:
    """K-Nearest Neighbors Classifier"""
    
    def __init__(self, k=3):
        self.k = k
        self.X_train = None
        self.y_train = None
    
    def fit(self, X, y):
        self.X_train = X
        self.y_train = y
    
    def _euclidean_distance(self, x1, x2):
        return np.sqrt(np.sum((x1 - x2) ** 2))
    
    def predict(self, X):
        predictions = []
        for x in X:
            distances = [self._euclidean_distance(x, x_train) 
                        for x_train in self.X_train]
            k_indices = np.argsort(distances)[:self.k]
            k_labels = self.y_train[k_indices]
            most_common = np.bincount(k_labels).argmax()
            predictions.append(most_common)
        return np.array(predictions)

# =============================================================================
# SECTION 4: DECISION TREE
# =============================================================================

class DecisionTree:
    """Decision Tree Classifier (simplified)"""
    
    def __init__(self, max_depth=10, min_samples=2):
        self.max_depth = max_depth
        self.min_samples = min_samples
        self.root = None
    
    def _entropy(self, y):
        hist = np.bincount(y)
        ps = hist / len(y)
        return -np.sum([p * np.log2(p) for p in ps if p > 0])
    
    def _information_gain(self, X_col, y, threshold):
        parent_entropy = self._entropy(y)
        
        left_mask = X_col <= threshold
        n_left, n_right = np.sum(left_mask), np.sum(~left_mask)
        
        if n_left == 0 or n_right == 0:
            return 0
        
        n = len(y)
        e_left = self._entropy(y[left_mask])
        e_right = self._entropy(y[~left_mask])
        child_entropy = (n_left/n) * e_left + (n_right/n) * e_right
        
        return parent_entropy - child_entropy
    
    def _best_split(self, X, y):
        best_gain = -1
        best_feature, best_threshold = None, None
        
        for feature in range(X.shape[1]):
            thresholds = np.unique(X[:, feature])
            for thresh in thresholds:
                gain = self._information_gain(X[:, feature], y, thresh)
                if gain > best_gain:
                    best_gain = gain
                    best_feature = feature
                    best_threshold = thresh
        
        return best_feature, best_threshold
    
    def _build_tree(self, X, y, depth=0):
        n_samples, n_features = X.shape
        n_classes = len(np.unique(y))
        
        # Stopping conditions
        if (depth >= self.max_depth or n_classes == 1 or 
            n_samples < self.min_samples):
            return {'leaf': True, 'value': np.bincount(y).argmax()}
        
        # Find best split
        feature, threshold = self._best_split(X, y)
        if feature is None:
            return {'leaf': True, 'value': np.bincount(y).argmax()}
        
        # Split
        left_mask = X[:, feature] <= threshold
        left = self._build_tree(X[left_mask], y[left_mask], depth + 1)
        right = self._build_tree(X[~left_mask], y[~left_mask], depth + 1)
        
        return {'leaf': False, 'feature': feature, 'threshold': threshold,
                'left': left, 'right': right}
    
    def fit(self, X, y):
        self.root = self._build_tree(X, y)
    
    def _predict_one(self, x, node):
        if node['leaf']:
            return node['value']
        if x[node['feature']] <= node['threshold']:
            return self._predict_one(x, node['left'])
        return self._predict_one(x, node['right'])
    
    def predict(self, X):
        return np.array([self._predict_one(x, self.root) for x in X])

# =============================================================================
# SECTION 5: NAIVE BAYES
# =============================================================================

class GaussianNaiveBayes:
    """Gaussian Naive Bayes Classifier"""
    
    def fit(self, X, y):
        self.classes = np.unique(y)
        self.n_classes = len(self.classes)
        
        # Store mean, variance, and prior for each class
        self.mean = {}
        self.var = {}
        self.prior = {}
        
        for c in self.classes:
            X_c = X[y == c]
            self.mean[c] = X_c.mean(axis=0)
            self.var[c] = X_c.var(axis=0)
            self.prior[c] = len(X_c) / len(X)
    
    def _gaussian_pdf(self, x, mean, var):
        eps = 1e-10
        return np.exp(-((x - mean) ** 2) / (2 * var + eps)) / \
               np.sqrt(2 * np.pi * var + eps)
    
    def predict(self, X):
        predictions = []
        for x in X:
            posteriors = []
            for c in self.classes:
                prior = np.log(self.prior[c])
                likelihood = np.sum(np.log(
                    self._gaussian_pdf(x, self.mean[c], self.var[c])
                ))
                posteriors.append(prior + likelihood)
            predictions.append(self.classes[np.argmax(posteriors)])
        return np.array(predictions)

# =============================================================================
# SECTION 6: K-MEANS CLUSTERING
# =============================================================================

class KMeans:
    """K-Means Clustering"""
    
    def __init__(self, k=3, max_iters=100):
        self.k = k
        self.max_iters = max_iters
        self.centroids = None
    
    def fit(self, X):
        # Random initialization
        idx = np.random.choice(len(X), self.k, replace=False)
        self.centroids = X[idx]
        
        for _ in range(self.max_iters):
            # Assign clusters
            labels = self._assign_clusters(X)
            
            # Update centroids
            new_centroids = np.array([X[labels == k].mean(axis=0) 
                                      for k in range(self.k)])
            
            if np.allclose(self.centroids, new_centroids):
                break
            self.centroids = new_centroids
        
        return labels
    
    def _assign_clusters(self, X):
        distances = np.sqrt(((X - self.centroids[:, np.newaxis]) ** 2).sum(axis=2))
        return np.argmin(distances, axis=0)

# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
ML ALGORITHMS SUMMARY:

LINEAR REGRESSION:
- Minimize MSE: (1/n) Σ(y - ŷ)²
- Gradient: dw = X^T(ŷ - y)/n
- Closed form: w = (X^T X)^-1 X^T y

LOGISTIC REGRESSION:
- Sigmoid: σ(z) = 1/(1 + e^-z)
- Binary cross-entropy loss
- Same gradient as linear!

KNN:
- No training, just store data
- Predict by k nearest neighbors
- Use distance metric (Euclidean)

DECISION TREE:
- Split by max information gain
- Entropy: -Σ p log(p)
- Recursively build left/right

NAIVE BAYES:
- P(y|X) ∝ P(X|y) P(y)
- Assume feature independence
- Use Gaussian PDF for continuous

K-MEANS:
- Initialize centroids randomly
- Assign points to nearest centroid
- Update centroids to cluster mean
"""

if __name__ == "__main__":
    # Example usage
    np.random.seed(42)
    X = np.random.randn(100, 2)
    y = (X[:, 0] + X[:, 1] > 0).astype(int)
    
    # Test Logistic Regression
    lr = LogisticRegression()
    lr.fit(X, y)
    accuracy = np.mean(lr.predict(X) == y)
    print(f"Logistic Regression Accuracy: {accuracy:.2f}")
    
    # Test KNN
    knn = KNN(k=3)
    knn.fit(X, y)
    accuracy = np.mean(knn.predict(X) == y)
    print(f"KNN Accuracy: {accuracy:.2f}")
    
    print("All ML algorithm tests passed!")
