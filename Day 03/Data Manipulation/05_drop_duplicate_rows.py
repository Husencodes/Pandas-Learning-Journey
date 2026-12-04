# Remove Duplicate Rows

# Import Pandas
import pandas as pd

# Create student data containing duplicate rows
data = {
    "Name": ["Husen", "Rahul", "Husen", "Aman"],
    "Marks": [85, 90, 85, 78]
}

# Create DataFrame
df = pd.DataFrame(data)

# Remove duplicate rows
df = df.drop_duplicates()

# Display DataFrame without duplicates
print(df)



# .drop_duplicates() removes repeated rows.
# It keeps the first occurrence by default.
# The duplicate Husen record is removed.