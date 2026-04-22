import numpy as np

def clean_dataset(df):

    # Handle missing values (SAFE way)
    df['Age'] = df['Age'].fillna(df['Age'].mean())

    # Remove duplicates
    df = df.drop_duplicates()

    # Remove outliers using IQR
    Q1 = df[['Math','Science']].quantile(0.25)
    Q3 = df[['Math','Science']].quantile(0.75)
    IQR = Q3 - Q1

    df = df[~((df[['Math','Science']] < (Q1 - 1.5 * IQR)) | 
              (df[['Math','Science']] > (Q3 + 1.5 * IQR))).any(axis=1)]

    return df