#Scenario 3: Missing Value Handling
#Task: A dataset has missing values in the "income" column. Write code to:

#1. Replace missing values with the median if the data is normally distributed.

#. Replace with the mode if skewed.
#Use Pandas and a skewness threshold of 0.5.

import pandas as pd

def handle_missing_income(df):
    skew_value = df['income'].skew()
    
    if abs(skew_value) < 0.5:
        fill_value = df['income'].median()
    else:
        fill_value = df['income'].mode()[0]
    
    df['income'].fillna(fill_value, inplace=True)
    
    return df

