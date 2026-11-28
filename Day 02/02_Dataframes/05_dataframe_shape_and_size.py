'''The shape attribute is used to find the number of rows and columns in a DataFrame.

The size attribute is used to find the total number of elements in a DataFrame.
'''


import pandas as pd

data = {
    "Name": ["Husen", "Rahul", "Aman"],
    "Age": [20, 21, 19],
    "Marks": [85, 90, 95]
}

df = pd.DataFrame(data)

print("Shape:", df.shape)
print("Size:", df.size)
print("Rows:", len(df))
print("Columns:", len(df.columns))
