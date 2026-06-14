import pandas as pd
import numpy as np

def clean_dataset(df):
    df = df.drop_duplicates()
    df = df.ffill()
    df = df.replace([np.inf, -np.inf], np.nan).dropna()
    return df

def detect_outliers(df, column):
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)
    IQR = Q3 - Q1
    return df[(df[column] < Q1 - 1.5 * IQR) | (df[column] > Q3 + 1.5 * IQR)]
