#Scenario 4: Text Pre-processing
#Task: Clean a text column in a DataFrame by:

#1. Converting to lowercase.

#2. Removing special characters (e.g., !, @).

#3. Tokenizing the text.

import pandas as pd
import re

def preprocess_text(df, column_name):
    
    df[column_name] = df[column_name].str.lower()
    
    df[column_name] = df[column_name].apply(lambda x: re.sub(r'[^a-z0-9\s]', '', x))
    
    df[column_name] = df[column_name].apply(lambda x: x.split())
    
    return df