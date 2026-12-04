# Rename Columns

# Import Pandas
import pandas as pd

# Create student data
data = {
    "Name": ["Husen", "Rahul", "Aman"],
    "Marks": [85, 90, 78]
}

# Create DataFrame
df = pd.DataFrame(data)

# Rename the column names
df = df.rename(columns={
    "Name": "Student_Name",
    "Marks": "Total_Marks"
})

# Display updated DataFrame
print(df)

'''.rename() changes existing column names.

columns={} specifies old and new column names.

The original data remains unchanged.
'''