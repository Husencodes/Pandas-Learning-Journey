#Remove Multiple Columns

# Import Pandas
import pandas as pd

# Create student data
data = {
    "Name": ["Husen", "Rahul", "Aman"],
    "Age": [20, 21, 19],
    "Marks": [85, 90, 78],
    "City": ["Koppal", "Hubli", "Mysore"]
}

# Create DataFrame
df = pd.DataFrame(data)

# Remove Age and City columns
df = df.drop(columns=["Age", "City"])

# Display updated DataFrame
print(df)