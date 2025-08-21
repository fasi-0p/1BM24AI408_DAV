#!/usr/bin/env python
# coding: utf-8

# In[3]:


import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv(r"C:\Users\Admin\Desktop\DAV dataset.csv")


# In[25]:


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r'C:\Users\Admin\Desktop\DAV_DS1.csv')

fig, axs = plt.subplots(1, 3, figsize=(18, 5))

# Bar plot: Smoker count
df['Smoker'].value_counts().plot(kind='bar', ax=axs[0], color='skyblue')
axs[0].set_title('Smoker Count')
axs[0].set_xlabel('Smoker')
axs[0].set_ylabel('Count')

# Line plot: Age vs Height
df.sort_values('Age').plot(x='Age', y='Height', ax=axs[1], marker='o', color='green', legend=False)
axs[1].set_title('Age vs Height')
axs[1].set_xlabel('Age')
axs[1].set_ylabel('Height')

# Scatter plot: Weight vs Height by Alcoholic
sns.scatterplot(data=df, x='Weight', y='Height', hue='Alcoholic', ax=axs[2])
axs[2].set_title('Weight vs Height (Alcoholic)')
axs[2].set_xlabel('Weight')
axs[2].set_ylabel('Height')

plt.tight_layout()
plt.show()


#sns
import matplotlib.pyplot as plt
import seaborn as sns

# Create a figure with 3 subplots
fig, axs = plt.subplots(1, 3, figsize=(18, 5))

sns.barplot(x='Age', y='Weight', data=df, ax=axs[0], palette='Blues_d')
axs[0].set_title('Bar Graph (Age vs Weight)')

sns.lineplot(x='Age', y='Height', data=df, ax=axs[1], marker='o', color='green')
axs[1].set_title('Line Graph (Age vs Height)')

sns.scatterplot(x='Weight', y='Height', data=df, ax=axs[2], color='red')
axs[2].set_title('Scatter Plot (Gender vs Smoker)')

plt.show()


# In[37]:


#PIE Chart
import pandas as pd
import matplotlib.pyplot as plt

# Sample data (replace with actual file reading if needed)
data = pd.read_csv(r'C:\Users\Admin\Desktop\Subjects dataset.csv')
df = pd.DataFrame(data)

# Count pass (1s) and fail (0s)
passes = (df == 1).sum(axis=1).values[0]
fails = (df == 0).sum(axis=1).values[0]

# Pie chart labels and data
labels = ['Passed Subjects', 'Failed Subjects']
sizes = [passes, fails]
colors = ['green', 'blue']

# Plot
plt.figure(figsize=(6, 6))
plt.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=140)
plt.title('Student Pass/Fail Distribution')
plt.axis('equal') 
plt.show()


# In[50]:


import pandas as pd

# Load the dataset
df = pd.read_csv(r"C:\Users\Admin\Desktop\indian_liver_patient.csv")

# Find rows with missing values
missing_rows = df[df.isna().any(axis=1)]

print("Top 5 rows that have missing values:")
print(missing_rows.head())

# Drop rows with missing values
df_cleaned = df.dropna()

# Show the corresponding cleaned rows after removal (i.e., rows without missing data)
print("\nTop 5 rows from cleaned data (no missing values):")
print(df_cleaned.head())


# In[54]:


import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\Admin\Desktop\indian_liver_patient.csv")

cols = ['Age', 'Total_Bilirubin']

corr = df[cols].corr()

sns.heatmap(corr)
plt.show()

