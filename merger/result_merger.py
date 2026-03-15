import pandas as pd

def merge_results(df1, df2, join_key):

    result = pd.merge(df1, df2, on=join_key)

    return result