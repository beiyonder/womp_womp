"""
Scikit-learn Patterns
=====================
Common sklearn patterns for ML pipelines.

Topics: Preprocessing, Pipelines, Model Selection, Feature Engineering
Author: Study Material for Interview Preparation
"""

# =============================================================================
# SECTION 1: DATA PREPROCESSING
# =============================================================================

"""
from sklearn.preprocessing import StandardScaler, MinMaxScaler, LabelEncoder
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder

# Standardization (zero mean, unit variance)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)  # Use same params!

# Normalization (0-1 range)
normalizer = MinMaxScaler()
X_normalized = normalizer.fit_transform(X)

# Label Encoding (for ordinal/target)
le = LabelEncoder()
y_encoded = le.fit_transform(y)

# One-Hot Encoding (for nominal)
ohe = OneHotEncoder(sparse=False, drop='first')
X_encoded = ohe.fit_transform(X_categorical)
"""

# =============================================================================
# SECTION 2: TRAIN-TEST SPLIT
# =============================================================================

"""
from sklearn.model_selection import train_test_split

# Basic split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Stratified split (maintains class proportions)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)

# Three-way split (train/val/test)
X_temp, X_test, y_temp, y_test = train_test_split(X, y, test_size=0.2)
X_train, X_val, y_train, y_val = train_test_split(X_temp, y_temp, test_size=0.25)
"""

# =============================================================================
# SECTION 3: PIPELINES
# =============================================================================

"""
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer

# Simple pipeline
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('classifier', LogisticRegression())
])

# Fit and predict
pipeline.fit(X_train, y_train)
y_pred = pipeline.predict(X_test)

# Column transformer for mixed types
numeric_features = ['age', 'income']
categorical_features = ['gender', 'country']

preprocessor = ColumnTransformer(
    transformers=[
        ('num', Pipeline([
            ('imputer', SimpleImputer(strategy='median')),
            ('scaler', StandardScaler())
        ]), numeric_features),
        ('cat', Pipeline([
            ('imputer', SimpleImputer(strategy='most_frequent')),
            ('encoder', OneHotEncoder(handle_unknown='ignore'))
        ]), categorical_features)
    ]
)

# Full pipeline with preprocessing + model
full_pipeline = Pipeline([
    ('preprocessor', preprocessor),
    ('classifier', RandomForestClassifier())
])
"""

# =============================================================================
# SECTION 4: CROSS-VALIDATION
# =============================================================================

"""
from sklearn.model_selection import cross_val_score, KFold, StratifiedKFold

# Basic cross-validation
scores = cross_val_score(model, X, y, cv=5, scoring='accuracy')
print(f"Mean: {scores.mean():.3f}, Std: {scores.std():.3f}")

# Custom folds
kfold = KFold(n_splits=5, shuffle=True, random_state=42)
stratified_kfold = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

for train_idx, val_idx in kfold.split(X):
    X_train, X_val = X[train_idx], X[val_idx]
    y_train, y_val = y[train_idx], y[val_idx]
    # Train and evaluate

# Cross-validate with multiple metrics
from sklearn.model_selection import cross_validate
results = cross_validate(model, X, y, cv=5, 
                        scoring=['accuracy', 'f1', 'roc_auc'],
                        return_train_score=True)
"""

# =============================================================================
# SECTION 5: HYPERPARAMETER TUNING
# =============================================================================

"""
from sklearn.model_selection import GridSearchCV, RandomizedSearchCV

# Grid Search
param_grid = {
    'n_estimators': [100, 200, 300],
    'max_depth': [5, 10, 15, None],
    'min_samples_split': [2, 5, 10]
}

grid_search = GridSearchCV(
    RandomForestClassifier(),
    param_grid,
    cv=5,
    scoring='accuracy',
    n_jobs=-1,
    verbose=1
)
grid_search.fit(X_train, y_train)

print(f"Best params: {grid_search.best_params_}")
print(f"Best score: {grid_search.best_score_:.3f}")

# Randomized Search (faster for large param spaces)
from scipy.stats import randint, uniform

param_distributions = {
    'n_estimators': randint(100, 500),
    'max_depth': randint(5, 20),
    'min_samples_split': randint(2, 15)
}

random_search = RandomizedSearchCV(
    RandomForestClassifier(),
    param_distributions,
    n_iter=50,  # Number of random combinations
    cv=5,
    random_state=42
)
"""

# =============================================================================
# SECTION 6: FEATURE SELECTION
# =============================================================================

"""
from sklearn.feature_selection import (
    SelectKBest, f_classif, mutual_info_classif,
    RFE, SelectFromModel
)

# Filter methods (statistical tests)
selector = SelectKBest(score_func=f_classif, k=10)
X_selected = selector.fit_transform(X, y)

# Recursive Feature Elimination
from sklearn.linear_model import LogisticRegression
rfe = RFE(LogisticRegression(), n_features_to_select=10)
X_rfe = rfe.fit_transform(X, y)
print(f"Selected features: {rfe.support_}")

# SelectFromModel (importance-based)
from sklearn.ensemble import RandomForestClassifier
selector = SelectFromModel(RandomForestClassifier(n_estimators=100))
X_selected = selector.fit_transform(X, y)
"""

# =============================================================================
# SECTION 7: COMMON MODELS
# =============================================================================

"""
# CLASSIFICATION
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier

# REGRESSION  
from sklearn.linear_model import LinearRegression, Ridge, Lasso, ElasticNet
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.svm import SVR

# CLUSTERING
from sklearn.cluster import KMeans, DBSCAN, AgglomerativeClustering
from sklearn.mixture import GaussianMixture

# DIMENSIONALITY REDUCTION
from sklearn.decomposition import PCA, TruncatedSVD
from sklearn.manifold import TSNE
"""

# =============================================================================
# SECTION 8: HANDLING IMBALANCED DATA
# =============================================================================

"""
# Option 1: Class weights
model = RandomForestClassifier(class_weight='balanced')

# Option 2: Oversampling with SMOTE (requires imbalanced-learn)
from imblearn.over_sampling import SMOTE
smote = SMOTE(random_state=42)
X_resampled, y_resampled = smote.fit_resample(X_train, y_train)

# Option 3: Undersampling
from imblearn.under_sampling import RandomUnderSampler
rus = RandomUnderSampler(random_state=42)
X_resampled, y_resampled = rus.fit_resample(X_train, y_train)

# Option 4: Stratified sampling
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y
)
"""

# =============================================================================
# SECTION 9: EXAMPLE COMPLETE PIPELINE
# =============================================================================

def complete_pipeline_example():
    """Complete sklearn pipeline example"""
    code = '''
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

# Load data
X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Create pipeline
pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('clf', RandomForestClassifier())
])

# Hyperparameter tuning
param_grid = {
    'clf__n_estimators': [50, 100, 200],
    'clf__max_depth': [3, 5, 7]
}

grid_search = GridSearchCV(pipeline, param_grid, cv=5, scoring='accuracy')
grid_search.fit(X_train, y_train)

# Evaluate
y_pred = grid_search.predict(X_test)
print(classification_report(y_test, y_pred))
'''
    return code

# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
SKLEARN BEST PRACTICES:

1. ALWAYS USE PIPELINES:
   - Prevents data leakage
   - Cleaner code
   - Easy deployment

2. PREPROCESSING:
   - fit_transform on train, transform on test
   - Handle missing values first
   - Scale after encoding

3. CROSS-VALIDATION:
   - Use StratifiedKFold for classification
   - Report mean and std
   - Use cross_validate for multiple metrics

4. HYPERPARAMETER TUNING:
   - GridSearchCV for small param spaces
   - RandomizedSearchCV for large spaces
   - Always nest CV (inner + outer)

5. IMBALANCED DATA:
   - Use class_weight='balanced'
   - Consider SMOTE or undersampling
   - Use stratified splits

6. FEATURE ENGINEERING:
   - Use ColumnTransformer for mixed types
   - Feature selection after preprocessing
   - Check feature importances
"""

if __name__ == "__main__":
    print("Sklearn Pipeline Example:")
    print(complete_pipeline_example())
    print("\nAll sklearn pattern examples ready!")
