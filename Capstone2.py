import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Creating dataset
df = pd.read_csv('Penguins Data.csv')
df.info

# Checking if any null values are present
print(df.isnull().sum())

# Visualising the null values
sns.heatmap(df.isnull(), cbar=False)
plt.title('Visualising Null Values')
plt.show()

# Handling numerical and string null values
df[['Gender', 'Comments']] = df[['Gender', 'Comments']].fillna(df[['Gender','Comments']].mode().iloc[0])

df[['Culmen Length (mm)', 'Culmen Depth (mm)', 'Flipper Length (mm)', 'Body Mass (g)', 'Delta 15 N (o/oo)', 'Delta 13 C (o/oo)']]= df[['Culmen Length (mm)', 'Culmen Depth (mm)', 'Flipper Length (mm)', 'Body Mass (g)', 'Delta 15 N (o/oo)', 'Delta 13 C (o/oo)']].interpolate()

df.info()

# Creating a pair plot for the dataset for all numerical features
sns.pairplot(data=df.select_dtypes(include='number'))
plt.title('Pair Plot for all features')
plt.show()

# Creating a heatmap between all features
numeric_df = df.select_dtypes(include='number')
sns.heatmap(numeric_df, annot=True, cmap='coolwarm')
plt.title('Heatmap for all numeric features')
plt.show()

# Creating boxplot for all features
plt.figure(figsize=(12,8))
sns.boxplot(data=df.select_dtypes(include='number'), palette='mako' )
plt.title('Box Plot for all Numerical Features')
plt.show()

# Creating Count plot for Gender feature
sns.countplot(data=df, x='Gender', color='blue')
plt.title('Count Plot For Gender')
plt.xlabel('Gender')
plt.show()