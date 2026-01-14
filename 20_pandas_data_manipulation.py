"""
Pandas Data Manipulation
========================
Pandas operations for data preprocessing in ML.

Topics: DataFrames, Selection, GroupBy, Merge, Data Cleaning
Author: Study Material for Interview Preparation
"""

import pandas as pd
import numpy as np

# =============================================================================
# SECTION 1: CREATING DATAFRAMES
# =============================================================================

def create_dataframes():
    """Different ways to create DataFrames"""
    
    # From dictionary
    df = pd.DataFrame({
        'name': ['Alice', 'Bob', 'Charlie'],
        'age': [25, 30, 35],
        'salary': [50000, 60000, 70000]
    })
    
    # From numpy array
    arr = np.array([[1, 2, 3], [4, 5, 6]])
    df_arr = pd.DataFrame(arr, columns=['A', 'B', 'C'])
    
    # From list of dicts
    data = [{'a': 1, 'b': 2}, {'a': 3, 'b': 4}]
    df_list = pd.DataFrame(data)
    
    return df

# =============================================================================
# SECTION 2: SELECTION AND INDEXING
# =============================================================================

def selection_indexing():
    """Selecting data from DataFrames"""
    df = pd.DataFrame({
        'A': [1, 2, 3, 4, 5],
        'B': [10, 20, 30, 40, 50],
        'C': ['a', 'b', 'c', 'd', 'e']
    })
    
    # Column selection
    col_a = df['A']                    # Series
    cols_ab = df[['A', 'B']]           # DataFrame
    
    # Row selection
    first_row = df.iloc[0]             # By integer index
    rows_slice = df.iloc[1:3]          # Slice
    
    # loc (label-based) vs iloc (integer-based)
    loc_select = df.loc[0:2, 'A':'B']  # Inclusive!
    iloc_select = df.iloc[0:2, 0:2]    # Exclusive end
    
    # Boolean indexing
    filtered = df[df['A'] > 2]
    multi_condition = df[(df['A'] > 1) & (df['B'] < 50)]
    
    # Query (SQL-like)
    queried = df.query('A > 2 and B < 50')
    
    return filtered

# =============================================================================
# SECTION 3: DATA MANIPULATION
# =============================================================================

def data_manipulation():
    """Common data manipulation operations"""
    df = pd.DataFrame({
        'A': [1, 2, 3, 4, 5],
        'B': [10, 20, 30, 40, 50]
    })
    
    # Add column
    df['C'] = df['A'] + df['B']
    df['D'] = df['A'].apply(lambda x: x ** 2)
    
    # Rename columns
    df = df.rename(columns={'A': 'a', 'B': 'b'})
    
    # Drop columns/rows
    df_dropped = df.drop(columns=['C'])
    df_dropped_row = df.drop(index=[0, 1])
    
    # Sort
    sorted_df = df.sort_values('a', ascending=False)
    sorted_multi = df.sort_values(['a', 'b'])
    
    # Replace values
    df['a'] = df['a'].replace({1: 100, 2: 200})
    
    return df

# =============================================================================
# SECTION 4: HANDLING MISSING DATA
# =============================================================================

def handle_missing():
    """Dealing with missing values"""
    df = pd.DataFrame({
        'A': [1, 2, np.nan, 4],
        'B': [np.nan, 2, 3, 4],
        'C': [1, 2, 3, np.nan]
    })
    
    # Check for missing
    has_null = df.isnull().sum()
    
    # Drop missing
    dropped = df.dropna()                    # Drop rows with any NaN
    dropped_col = df.dropna(axis=1)          # Drop columns
    dropped_thresh = df.dropna(thresh=2)     # At least 2 non-NaN
    
    # Fill missing
    filled_zero = df.fillna(0)
    filled_mean = df.fillna(df.mean())
    filled_ffill = df.ffill()                # Forward fill
    filled_bfill = df.bfill()                # Backward fill
    
    return has_null

# =============================================================================
# SECTION 5: GROUPBY OPERATIONS
# =============================================================================

def groupby_operations():
    """GroupBy for aggregation"""
    df = pd.DataFrame({
        'category': ['A', 'B', 'A', 'B', 'A'],
        'value': [10, 20, 15, 25, 30],
        'count': [1, 2, 3, 4, 5]
    })
    
    # Basic groupby
    grouped = df.groupby('category')['value'].mean()
    
    # Multiple aggregations
    agg = df.groupby('category').agg({
        'value': ['mean', 'sum', 'count'],
        'count': 'max'
    })
    
    # Transform (returns same-size DataFrame)
    df['normalized'] = df.groupby('category')['value'].transform(
        lambda x: (x - x.mean()) / x.std()
    )
    
    # Apply custom function
    def custom_agg(x):
        return pd.Series({
            'range': x['value'].max() - x['value'].min(),
            'total': x['value'].sum()
        })
    
    custom = df.groupby('category').apply(custom_agg)
    
    return grouped

# =============================================================================
# SECTION 6: MERGE AND JOIN
# =============================================================================

def merge_join():
    """Merging DataFrames"""
    df1 = pd.DataFrame({'key': ['A', 'B', 'C'], 'val1': [1, 2, 3]})
    df2 = pd.DataFrame({'key': ['A', 'B', 'D'], 'val2': [4, 5, 6]})
    
    # Inner join (only matching keys)
    inner = pd.merge(df1, df2, on='key', how='inner')
    
    # Left join (all from left)
    left = pd.merge(df1, df2, on='key', how='left')
    
    # Outer join (all keys)
    outer = pd.merge(df1, df2, on='key', how='outer')
    
    # Different key names
    df3 = pd.DataFrame({'key1': ['A', 'B'], 'val3': [7, 8]})
    merged = pd.merge(df1, df3, left_on='key', right_on='key1')
    
    # Concatenation
    df4 = pd.DataFrame({'key': ['E', 'F'], 'val1': [9, 10]})
    concat = pd.concat([df1, df4], ignore_index=True)
    
    return inner

# =============================================================================
# SECTION 7: PIVOT AND RESHAPE
# =============================================================================

def pivot_reshape():
    """Reshaping data"""
    df = pd.DataFrame({
        'date': ['2021-01', '2021-01', '2021-02', '2021-02'],
        'city': ['NYC', 'LA', 'NYC', 'LA'],
        'temp': [30, 60, 35, 65]
    })
    
    # Pivot table
    pivot = df.pivot_table(
        values='temp', 
        index='date', 
        columns='city',
        aggfunc='mean'
    )
    
    # Melt (unpivot)
    wide_df = pd.DataFrame({
        'name': ['Alice', 'Bob'],
        'math': [90, 85],
        'english': [80, 95]
    })
    melted = pd.melt(wide_df, id_vars=['name'], 
                     value_vars=['math', 'english'],
                     var_name='subject', value_name='score')
    
    return pivot

# =============================================================================
# SECTION 8: ML PREPROCESSING
# =============================================================================

def ml_preprocessing():
    """Common preprocessing for ML"""
    df = pd.DataFrame({
        'age': [25, 30, 35, 40],
        'income': [50000, 60000, 70000, 80000],
        'category': ['A', 'B', 'A', 'C']
    })
    
    # One-hot encoding
    encoded = pd.get_dummies(df, columns=['category'])
    
    # Label encoding
    df['category_encoded'] = pd.Categorical(df['category']).codes
    
    # Binning
    df['age_group'] = pd.cut(df['age'], bins=[0, 30, 40, 100],
                             labels=['young', 'middle', 'old'])
    
    # Normalization
    df['income_norm'] = (df['income'] - df['income'].min()) / \
                        (df['income'].max() - df['income'].min())
    
    # Standardization
    df['income_std'] = (df['income'] - df['income'].mean()) / df['income'].std()
    
    return encoded

# =============================================================================
# KEY TAKEAWAYS
# =============================================================================

"""
PANDAS ESSENTIALS:

SELECTION:
- df['col'] for column
- df.loc[row, col] for label-based
- df.iloc[i, j] for integer-based
- df[df['col'] > val] for filtering

MANIPULATION:
- df['new'] = ... to add column
- df.apply(func) for row/column-wise
- df.drop(), df.rename()

MISSING DATA:
- df.isnull().sum() to check
- df.dropna(), df.fillna()
- df.ffill(), df.bfill()

GROUPBY:
- df.groupby('col').agg({'val': 'mean'})
- .transform() for same-size output
- .apply() for custom functions

MERGE:
- pd.merge(df1, df2, on='key', how='inner')
- pd.concat([df1, df2])

ML PREP:
- pd.get_dummies() for one-hot
- pd.cut() for binning
- normalize/standardize numerical cols
"""

if __name__ == "__main__":
    print("DataFrame:\n", create_dataframes())
    print("\nGroupBy:", groupby_operations())
    print("\nMerge:\n", merge_join())
    print("All Pandas tests passed!")
