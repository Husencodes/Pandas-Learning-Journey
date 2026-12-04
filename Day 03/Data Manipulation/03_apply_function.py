# Apply Function to a Column

# Import Pandas
import pandas as pd

# Create student data
data = {
    "Name": ["Husen", "Rahul", "Aman"],
    "Marks": [85, 90, 78]
}

# Create DataFrame
df = pd.DataFrame(data)

# Define a function to add 5 marks
def add_bonus(marks):
    return marks + 5

# Apply the function to the Marks column
df["Marks"] = df["Marks"].apply(add_bonus)

# Display updated DataFrame
print(df)