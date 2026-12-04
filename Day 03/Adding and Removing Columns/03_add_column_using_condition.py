# Add Column Using Condition


# Import Pandas
import pandas as pd

# Create student data
data = {
    "Name": ["Husen", "Rahul", "Aman", "Arun"],
    "Marks": [85, 90, 35, 45]
}

# Create DataFrame
df = pd.DataFrame(data)

# Add Result column based on marks
df["Result"] = df["Marks"].apply(
    lambda marks: "Pass" if marks >= 40 else "Fail"
)

# Display updated DataFrame
print(df)