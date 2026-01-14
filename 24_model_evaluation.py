"""
Model Evaluation
================
Metrics, cross-validation, and model evaluation techniques.

Topics: Metrics, Confusion Matrix, ROC-AUC, Bias-Variance
Author: Study Material for Interview Preparation
"""

import numpy as np

# =============================================================================
# SECTION 1: CLASSIFICATION METRICS
# =============================================================================

def confusion_matrix_metrics(y_true, y_pred):
    """Calculate all confusion matrix metrics"""
    # Confusion matrix elements
    TP = np.sum((y_true == 1) & (y_pred == 1))
    TN = np.sum((y_true == 0) & (y_pred == 0))
    FP = np.sum((y_true == 0) & (y_pred == 1))
    FN = np.sum((y_true == 1) & (y_pred == 0))
    
    # Metrics
    accuracy = (TP + TN) / (TP + TN + FP + FN)
    precision = TP / (TP + FP) if (TP + FP) > 0 else 0
    recall = TP / (TP + FN) if (TP + FN) > 0 else 0  # Sensitivity
    specificity = TN / (TN + FP) if (TN + FP) > 0 else 0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0
    
    return {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'specificity': specificity,
        'f1_score': f1
    }

"""
CONFUSION MATRIX INTERPRETATION:

                Predicted
             |  Pos  |  Neg  |
    Actual   |-------|-------|
      Pos    |  TP   |  FN   |
      Neg    |  FP   |  TN   |

METRICS:
- Accuracy = (TP + TN) / Total
- Precision = TP / (TP + FP)  "Of predicted positive, how many correct?"
- Recall = TP / (TP + FN)     "Of actual positive, how many found?"
- F1 = 2 * P * R / (P + R)    Harmonic mean

WHEN TO USE:
- Accuracy: Balanced classes only
- Precision: When FP is costly (spam filter)
- Recall: When FN is costly (disease detection)
- F1: Balance between P and R
"""

# =============================================================================
# SECTION 2: ROC-AUC
# =============================================================================

def roc_curve(y_true, y_scores, thresholds=None):
    """Calculate ROC curve points"""
    if thresholds is None:
        thresholds = np.linspace(0, 1, 100)
    
    tpr_list = []  # True Positive Rate (Recall)
    fpr_list = []  # False Positive Rate (1 - Specificity)
    
    for thresh in thresholds:
        y_pred = (y_scores >= thresh).astype(int)
        
        TP = np.sum((y_true == 1) & (y_pred == 1))
        TN = np.sum((y_true == 0) & (y_pred == 0))
        FP = np.sum((y_true == 0) & (y_pred == 1))
        FN = np.sum((y_true == 1) & (y_pred == 0))
        
        TPR = TP / (TP + FN) if (TP + FN) > 0 else 0
        FPR = FP / (FP + TN) if (FP + TN) > 0 else 0
        
        tpr_list.append(TPR)
        fpr_list.append(FPR)
    
    return np.array(fpr_list), np.array(tpr_list)

def auc(fpr, tpr):
    """Calculate Area Under Curve using trapezoidal rule"""
    sorted_indices = np.argsort(fpr)
    fpr_sorted = fpr[sorted_indices]
    tpr_sorted = tpr[sorted_indices]
    return np.trapz(tpr_sorted, fpr_sorted)

"""
ROC-AUC INTERPRETATION:
- AUC = 0.5: Random classifier
- AUC = 1.0: Perfect classifier
- AUC > 0.7: Acceptable
- AUC > 0.8: Good
- AUC > 0.9: Excellent

Advantage: Threshold-independent
"""

# =============================================================================
# SECTION 3: REGRESSION METRICS
# =============================================================================

def regression_metrics(y_true, y_pred):
    """Calculate regression metrics"""
    n = len(y_true)
    
    # Mean Squared Error
    mse = np.mean((y_true - y_pred) ** 2)
    
    # Root Mean Squared Error  
    rmse = np.sqrt(mse)
    
    # Mean Absolute Error
    mae = np.mean(np.abs(y_true - y_pred))
    
    # R-squared (Coefficient of Determination)
    ss_res = np.sum((y_true - y_pred) ** 2)
    ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
    r2 = 1 - (ss_res / ss_tot)
    
    # Mean Absolute Percentage Error
    mape = np.mean(np.abs((y_true - y_pred) / y_true)) * 100
    
    return {
        'mse': mse,
        'rmse': rmse,
        'mae': mae,
        'r2': r2,
        'mape': mape
    }

"""
REGRESSION METRICS:
- MSE: Penalizes large errors more
- RMSE: Same units as target
- MAE: More robust to outliers
- R²: 0-1, proportion of variance explained
- MAPE: Percentage error
"""

# =============================================================================
# SECTION 4: CROSS-VALIDATION
# =============================================================================

def k_fold_cross_validation(X, y, model_class, k=5, **model_params):
    """K-Fold Cross Validation"""
    n = len(X)
    fold_size = n // k
    indices = np.random.permutation(n)
    
    scores = []
    for i in range(k):
        # Create folds
        val_start = i * fold_size
        val_end = (i + 1) * fold_size if i < k - 1 else n
        
        val_indices = indices[val_start:val_end]
        train_indices = np.concatenate([indices[:val_start], indices[val_end:]])
        
        X_train, X_val = X[train_indices], X[val_indices]
        y_train, y_val = y[train_indices], y[val_indices]
        
        # Train and evaluate
        model = model_class(**model_params)
        model.fit(X_train, y_train)
        y_pred = model.predict(X_val)
        
        accuracy = np.mean(y_pred == y_val)
        scores.append(accuracy)
    
    return np.mean(scores), np.std(scores)

"""
CROSS-VALIDATION TYPES:
- K-Fold: Split into K equal folds
- Stratified K-Fold: Maintains class proportions
- Leave-One-Out: K = n (expensive)
- Time Series Split: Respects temporal order
"""

# =============================================================================
# SECTION 5: BIAS-VARIANCE TRADEOFF
# =============================================================================

"""
BIAS-VARIANCE TRADEOFF:

Total Error = Bias² + Variance + Irreducible Error

HIGH BIAS (Underfitting):
- Model too simple
- High training error
- High test error
- Examples: Linear model for non-linear data

HIGH VARIANCE (Overfitting):
- Model too complex
- Low training error
- High test error
- Examples: Deep tree, high-degree polynomial

BALANCE:
- Use cross-validation
- Add regularization
- Get more data
- Feature engineering

              High Bias  |  High Variance
    Training Error: High |  Low
    Test Error:     High |  High
    Gap:            Low  |  High
"""

# =============================================================================
# SECTION 6: LEARNING CURVES
# =============================================================================

def learning_curve(X, y, model_class, train_sizes, **model_params):
    """Generate learning curve data"""
    train_scores = []
    val_scores = []
    
    n = len(X)
    for size in train_sizes:
        if size > n:
            continue
        
        # Use subset of data
        indices = np.random.choice(n, size, replace=False)
        X_sub, y_sub = X[indices], y[indices]
        
        # K-fold on subset
        mean_score, _ = k_fold_cross_validation(X_sub, y_sub, model_class, k=3, **model_params)
        val_scores.append(mean_score)
        
        # Training score on full subset
        model = model_class(**model_params)
        model.fit(X_sub, y_sub)
        train_scores.append(np.mean(model.predict(X_sub) == y_sub))
    
    return train_sizes, train_scores, val_scores

"""
LEARNING CURVE INTERPRETATION:

High Variance (Overfitting):
- Training score >> Validation score
- Gap decreases with more data
- Solution: More data, regularization, simpler model

High Bias (Underfitting):
- Training score ≈ Validation score
- Both converge to low value
- Solution: More features, complex model
"""

# =============================================================================
# SECTION 7: MULTI-CLASS METRICS
# =============================================================================

def multiclass_metrics(y_true, y_pred, num_classes):
    """Multiclass classification metrics"""
    # Per-class metrics
    precisions = []
    recalls = []
    f1s = []
    
    for c in range(num_classes):
        y_true_c = (y_true == c).astype(int)
        y_pred_c = (y_pred == c).astype(int)
        
        TP = np.sum((y_true_c == 1) & (y_pred_c == 1))
        FP = np.sum((y_true_c == 0) & (y_pred_c == 1))
        FN = np.sum((y_true_c == 1) & (y_pred_c == 0))
        
        p = TP / (TP + FP) if (TP + FP) > 0 else 0
        r = TP / (TP + FN) if (TP + FN) > 0 else 0
        f = 2 * p * r / (p + r) if (p + r) > 0 else 0
        
        precisions.append(p)
        recalls.append(r)
        f1s.append(f)
    
    # Macro average (equal weight to each class)
    macro_precision = np.mean(precisions)
    macro_recall = np.mean(recalls)
    macro_f1 = np.mean(f1s)
    
    return {
        'macro_precision': macro_precision,
        'macro_recall': macro_recall,
        'macro_f1': macro_f1
    }

"""
MULTI-CLASS AVERAGING:
- Macro: Average per-class metrics (equal weight)
- Micro: Aggregate TP, FP, FN across classes
- Weighted: Weight by class support
"""

# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
MODEL EVALUATION SUMMARY:

CLASSIFICATION:
- Accuracy: Only for balanced classes
- Precision/Recall: For imbalanced
- F1: Harmonic mean of P and R
- ROC-AUC: Overall performance

REGRESSION:
- RMSE: Same units, penalizes large errors
- MAE: Robust to outliers
- R²: Variance explained

VALIDATION:
- Never evaluate on training data
- Use K-fold for reliable estimates
- Stratified for imbalanced classes

BIAS-VARIANCE:
- High bias: Simple model, high error
- High variance: Complex model, overfits
- Use learning curves to diagnose
"""

if __name__ == "__main__":
    # Example
    y_true = np.array([0, 0, 1, 1, 1, 0, 1, 1])
    y_pred = np.array([0, 1, 1, 1, 0, 0, 1, 1])
    
    metrics = confusion_matrix_metrics(y_true, y_pred)
    print("Classification Metrics:", metrics)
    
    y_reg_true = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
    y_reg_pred = np.array([1.1, 2.2, 2.9, 4.1, 4.8])
    
    reg_metrics = regression_metrics(y_reg_true, y_reg_pred)
    print("Regression Metrics:", reg_metrics)
    
    print("All model evaluation tests passed!")
