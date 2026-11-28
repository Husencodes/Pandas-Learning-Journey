''' In Pandas, filtering rows means selecting only those rows that satisfy a particular condition.

For example:
- Students who scored more than 80 marks.
- Students whose age is above 20.
- Students who belong to a particular category.

This is called Boolean Filtering.

Syntax = df[(condition1) & (condition2)]
         df[df["column"] > value]

'''



import pandas as pd

data = {
    "Name": ["Husen", "Rahul", "Aman", "Arun"],
    "Marks": [85, 90, 78, 95]
}

df = pd.DataFrame(data)

result = df[df["Marks"] > 85]

print(result)
