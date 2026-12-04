# Change Column Values

# Import Pandas
import pandas as pd

# Create student data
data = {
    "Name": ["Husen", "Rahul", "Aman"],
    "Marks": [85, 90, 78]
}

# Create DataFrame
df = pd.DataFrame(data)

# Add 5 marks to every student's marks
df["Marks"] = df["Marks"] + 5

# Display updated DataFrame
print(df)
