import pandas as pd
import numpy as np
import pytest
import sys
import os

# Add the notebook directory to sys.path to import utils
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'notebook')))

from utils import q_summary_long

def test_q_summary_long_happy_path():
    df = pd.DataFrame({
        'cluster': [0, 0, 0, 0, 1, 1, 1, 1],
        'val': [1, 2, 3, 4, 10, 20, 30, 40]
    })
    result = q_summary_long(df, 'cluster', ['val'])

    # pandas quantile(0.5) for [1,2,3,4] is 2.5
    # q25 is 1.75, q75 is 3.25

    c0 = result[result['cluster'] == 0]
    assert c0['median'].values[0] == 2.5
    assert c0['q25'].values[0] == 1.75
    assert c0['q75'].values[0] == 3.25

    c1 = result[result['cluster'] == 1]
    assert c1['median'].values[0] == 25.0
    assert c1['q25'].values[0] == 17.5
    assert c1['q75'].values[0] == 32.5

def test_q_summary_long_non_numeric():
    df = pd.DataFrame({
        'cluster': [0, 0, 0],
        'val': ['1', '2', 'abc']
    })
    result = q_summary_long(df, 'cluster', ['val'])

    # val becomes [1.0, 2.0, NaN]
    # median of [1, 2, NaN] is 1.5
    assert result['median'].values[0] == 1.5

def test_q_summary_long_missing_values():
    df = pd.DataFrame({
        'cluster': [0, 0, 0],
        'val': [1, 2, np.nan]
    })
    result = q_summary_long(df, 'cluster', ['val'])
    assert result['median'].values[0] == 1.5

def test_q_summary_long_multiple_cols():
    df = pd.DataFrame({
        'cluster': [0, 0],
        'val1': [1, 2],
        'val2': [10, 20]
    })
    result = q_summary_long(df, 'cluster', ['val1', 'val2'])
    assert len(result) == 2
    assert set(result['feature']) == {'val1', 'val2'}
