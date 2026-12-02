import pandas as pd

# Sample Dataset
data = {
    'Name': ['John', 'Alice', 'Bob', 'Emma', 'David'],
    'Age': [25, 30, 22, 28, 35],
    'Department': ['IT', 'HR', 'Finance', 'IT', 'HR'],
    'Salary': [50000, 60000, 45000, 55000, 70000]
}

df = pd.DataFrame(data)

print("Complete Dataset:")
print(df)

print("\nUsing loc:")
print(df.loc[0:2, ['Name', 'Department']])

print("\nUsing iloc:")
print(df.iloc[0:3, 0:2])

print("\nSingle Column Selection:")
print(df['Name'])

print("\nMultiple Columns Selection:")
print(df[['Name', 'Salary']])
