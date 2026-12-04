# Add Column Using Calculation

# Import Pandas
import pandas as pd

# Create student data
data = {
    "Name": ["Husen", "Rahul", "Aman"],
    "Marks": [85, 90, 78]
}

# Create DataFrame
df = pd.DataFrame(data)

# Calculate and add bonus marks
df["Bonus"] = df["Marks"] + 5

# Display updated DataFrame
print(df)