# Add a New Column
# Import Pandas
import pandas as pd

# Create student data
data = {
    "Name": ["Husen", "Rahul", "Aman"],
    "Marks": [85, 90, 78]
}

# Create DataFrame
df = pd.DataFrame(data)

# Add a new Age column
df["Age"] = [20, 21, 19]

# Display updated DataFrame
print(df)


# df["Age"] creates a new column named Age.
# [20, 21, 19] assigns age values to each student.
# The new column is added to the DataFrame.