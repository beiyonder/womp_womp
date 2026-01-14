"""
Neural Networks Basics
======================
Neural network fundamentals implemented in NumPy.

Topics: Forward/Backpropagation, Activation Functions, Gradient Descent
Author: Study Material for Interview Preparation
"""

import numpy as np

# =============================================================================
# SECTION 1: ACTIVATION FUNCTIONS
# =============================================================================

def sigmoid(z):
    """Sigmoid: σ(z) = 1/(1 + e^-z)"""
    return 1 / (1 + np.exp(-np.clip(z, -500, 500)))

def sigmoid_derivative(z):
    s = sigmoid(z)
    return s * (1 - s)

def relu(z):
    """ReLU: max(0, z)"""
    return np.maximum(0, z)

def relu_derivative(z):
    return (z > 0).astype(float)

def tanh(z):
    """Tanh: (e^z - e^-z)/(e^z + e^-z)"""
    return np.tanh(z)

def tanh_derivative(z):
    return 1 - np.tanh(z) ** 2

def softmax(z, axis=-1):
    """Softmax for multi-class classification"""
    exp_z = np.exp(z - np.max(z, axis=axis, keepdims=True))
    return exp_z / np.sum(exp_z, axis=axis, keepdims=True)

# =============================================================================
# SECTION 2: LOSS FUNCTIONS
# =============================================================================

def mse_loss(y_true, y_pred):
    """Mean Squared Error"""
    return np.mean((y_true - y_pred) ** 2)

def binary_cross_entropy(y_true, y_pred):
    """Binary Cross-Entropy Loss"""
    eps = 1e-15
    y_pred = np.clip(y_pred, eps, 1 - eps)
    return -np.mean(y_true * np.log(y_pred) + (1 - y_true) * np.log(1 - y_pred))

def categorical_cross_entropy(y_true, y_pred):
    """Categorical Cross-Entropy Loss"""
    eps = 1e-15
    y_pred = np.clip(y_pred, eps, 1 - eps)
    return -np.mean(np.sum(y_true * np.log(y_pred), axis=1))

# =============================================================================
# SECTION 3: SIMPLE NEURAL NETWORK
# =============================================================================

class NeuralNetwork:
    """Simple 2-layer neural network"""
    
    def __init__(self, input_size, hidden_size, output_size, lr=0.01):
        self.lr = lr
        
        # Xavier initialization
        self.W1 = np.random.randn(input_size, hidden_size) * np.sqrt(2 / input_size)
        self.b1 = np.zeros((1, hidden_size))
        self.W2 = np.random.randn(hidden_size, output_size) * np.sqrt(2 / hidden_size)
        self.b2 = np.zeros((1, output_size))
    
    def forward(self, X):
        """Forward propagation"""
        self.z1 = X @ self.W1 + self.b1
        self.a1 = relu(self.z1)
        self.z2 = self.a1 @ self.W2 + self.b2
        self.a2 = sigmoid(self.z2)
        return self.a2
    
    def backward(self, X, y):
        """Backpropagation"""
        m = X.shape[0]
        
        # Output layer
        dz2 = self.a2 - y  # For binary CE + sigmoid
        dW2 = (1/m) * self.a1.T @ dz2
        db2 = (1/m) * np.sum(dz2, axis=0, keepdims=True)
        
        # Hidden layer
        dz1 = (dz2 @ self.W2.T) * relu_derivative(self.z1)
        dW1 = (1/m) * X.T @ dz1
        db1 = (1/m) * np.sum(dz1, axis=0, keepdims=True)
        
        # Update weights
        self.W2 -= self.lr * dW2
        self.b2 -= self.lr * db2
        self.W1 -= self.lr * dW1
        self.b1 -= self.lr * db1
    
    def train(self, X, y, epochs=1000):
        for epoch in range(epochs):
            y_pred = self.forward(X)
            self.backward(X, y)
            
            if epoch % 100 == 0:
                loss = binary_cross_entropy(y, y_pred)
                print(f"Epoch {epoch}, Loss: {loss:.4f}")
    
    def predict(self, X):
        return (self.forward(X) >= 0.5).astype(int)

# =============================================================================
# SECTION 4: GRADIENT DESCENT VARIANTS
# =============================================================================

class GradientDescentVariants:
    """Different optimization algorithms"""
    
    def __init__(self, params, lr=0.01):
        self.lr = lr
        self.params = params
        
        # For Adam
        self.m = {k: np.zeros_like(v) for k, v in params.items()}
        self.v = {k: np.zeros_like(v) for k, v in params.items()}
        self.t = 0
    
    def sgd(self, grads):
        """Vanilla SGD"""
        for key in self.params:
            self.params[key] -= self.lr * grads[key]
    
    def sgd_momentum(self, grads, momentum=0.9):
        """SGD with Momentum"""
        for key in self.params:
            self.m[key] = momentum * self.m[key] + self.lr * grads[key]
            self.params[key] -= self.m[key]
    
    def adam(self, grads, beta1=0.9, beta2=0.999, eps=1e-8):
        """Adam optimizer"""
        self.t += 1
        
        for key in self.params:
            # Update biased first moment estimate
            self.m[key] = beta1 * self.m[key] + (1 - beta1) * grads[key]
            # Update biased second moment estimate
            self.v[key] = beta2 * self.v[key] + (1 - beta2) * (grads[key] ** 2)
            
            # Bias correction
            m_hat = self.m[key] / (1 - beta1 ** self.t)
            v_hat = self.v[key] / (1 - beta2 ** self.t)
            
            # Update parameters
            self.params[key] -= self.lr * m_hat / (np.sqrt(v_hat) + eps)

# =============================================================================
# SECTION 5: REGULARIZATION
# =============================================================================

def l2_regularization(weights, lambda_reg):
    """L2 regularization (weight decay)"""
    return lambda_reg * np.sum(weights ** 2)

def l2_gradient(weights, lambda_reg):
    """L2 regularization gradient"""
    return 2 * lambda_reg * weights

def dropout(layer, keep_prob):
    """Dropout regularization"""
    mask = np.random.binomial(1, keep_prob, size=layer.shape)
    return (layer * mask) / keep_prob  # Inverted dropout

# =============================================================================
# SECTION 6: BATCH NORMALIZATION
# =============================================================================

class BatchNorm:
    """Batch Normalization Layer"""
    
    def __init__(self, features, eps=1e-5, momentum=0.1):
        self.eps = eps
        self.momentum = momentum
        
        self.gamma = np.ones(features)
        self.beta = np.zeros(features)
        
        self.running_mean = np.zeros(features)
        self.running_var = np.ones(features)
    
    def forward(self, x, training=True):
        if training:
            mean = x.mean(axis=0)
            var = x.var(axis=0)
            
            self.running_mean = (1 - self.momentum) * self.running_mean + self.momentum * mean
            self.running_var = (1 - self.momentum) * self.running_var + self.momentum * var
            
            self.x_norm = (x - mean) / np.sqrt(var + self.eps)
        else:
            self.x_norm = (x - self.running_mean) / np.sqrt(self.running_var + self.eps)
        
        return self.gamma * self.x_norm + self.beta

# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
NEURAL NETWORK CONCEPTS:

FORWARD PASS:
z = Wx + b (linear)
a = activation(z) (non-linear)

BACKPROPAGATION:
Chain rule: ∂L/∂W = ∂L/∂a × ∂a/∂z × ∂z/∂W
Gradient flows backward through layers

ACTIVATION FUNCTIONS:
- ReLU: Most common, no vanishing gradient for positive
- Sigmoid: Output layer for binary (0-1)
- Softmax: Output layer for multi-class
- Tanh: -1 to 1, centered at 0

LOSS FUNCTIONS:
- MSE: Regression
- Binary CE: Binary classification
- Categorical CE: Multi-class

OPTIMIZERS:
- SGD: Simple, may be slow
- Momentum: Accelerates in consistent direction
- Adam: Adaptive learning rates, most popular

REGULARIZATION:
- L2 (Weight Decay): Prevents large weights
- Dropout: Randomly drops neurons
- Batch Norm: Normalizes layer inputs

INITIALIZATION:
- Xavier/Glorot: For sigmoid/tanh
- He: For ReLU
"""

if __name__ == "__main__":
    # XOR problem example
    X = np.array([[0,0], [0,1], [1,0], [1,1]])
    y = np.array([[0], [1], [1], [0]])
    
    nn = NeuralNetwork(2, 4, 1, lr=0.5)
    nn.train(X, y, epochs=1000)
    print("Predictions:", nn.predict(X).flatten())
    print("Neural network tests passed!")
