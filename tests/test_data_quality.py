import pandas as pd

def test_required_columns_exist():
    df = pd.read_csv('data/raw/experimentation.csv')
    required = ['experiment_name','experiment_group','conversion_rate','confidence_level','decision_signal']
    assert all(col in df.columns for col in required)
