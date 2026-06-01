import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = {
    'Student': ['A', 'B', 'C', 'D', 'E'],
    'Marks': [85, 90, 78, 92, 88],
    'Hours_Studied': [4, 5, 3, 6, 5]
}

df = pd.DataFrame(data)

print(df)

# Bar Chart
plt.figure(figsize=(6,4))
plt.bar(df['Student'], df['Marks'])
plt.title('Student Marks')
plt.xlabel('Students')
plt.ylabel('Marks')
plt.show()

# Line Chart
plt.figure(figsize=(6,4))
plt.plot(df['Student'], df['Marks'], marker='o')
plt.title('Marks Trend')
plt.xlabel('Students')
plt.ylabel('Marks')
plt.show()

# Histogram
plt.figure(figsize=(6,4))
plt.hist(df['Marks'], bins=5)
plt.title('Distribution of Marks')
plt.xlabel('Marks')
plt.ylabel('Frequency')
plt.show()

# Scatter Plot
plt.figure(figsize=(6,4))
plt.scatter(df['Hours_Studied'], df['Marks'])
plt.title('Hours Studied vs Marks')
plt.xlabel('Hours Studied')
plt.ylabel('Marks')
plt.show()