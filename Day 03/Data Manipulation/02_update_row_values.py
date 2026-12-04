# Update Row Values

# Import Pandas
import pandas as pd

# Create student data
data = {
    "Name": ["Husen", "Rahul", "Aman"],
    "Marks": [85, 90, 78]
}

# Create DataFrame
df = pd.DataFrame(data)

# Update marks of the student at index 1
df.loc[1, "Marks"] = 95

# Display updated DataFrame
print(df)