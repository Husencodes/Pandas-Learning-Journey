# Remove a Single Column

# Import Pandas
import pandas as pd

# Create student data
data = {
    "Name": ["Husen", "Rahul", "Aman"],
    "Age": [20, 21, 19],
    "Marks": [85, 90, 78]
}

# Create DataFrame
df = pd.DataFrame(data)

# Remove the Age column
df = df.drop(columns=["Age"])

# Display updated DataFrame
print(df)