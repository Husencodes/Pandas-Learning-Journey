'''info() is a Pandas method used to display a summary of a DataFrame, 
including the number of rows, columns, column names, data types and memory usage.'''

import pandas as pd

data = {
    "Name": ["Husen", "Rahul", "Aman"],
    "Marks": [85, 90, 95]
}

df = pd.DataFrame(data)

print(df.info())
