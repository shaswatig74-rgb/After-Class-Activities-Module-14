import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Creating dataset
df = pd.read_csv('Penguins Data.csv')
print(df.info())
# Creating scatter plot between features - Culmen Length and body Mass,  and Culmen Depth and Body Mass

x = df['Culmen Length (mm)']
y = df['Body Mass (g)']

x2 = df['Culmen Depth (mm)']

plt.scatter(x,y,c='red', marker='o', linewidths=2, edgecolors='blue')
plt.title('Scatter Plot between Culmen Length (mm) and Body Mass (g)')
plt.xlabel('Culmen Length (mm)')
plt.ylabel('Body Mass (g)')
plt.show()
plt.scatter(x2, y, c='green', marker='s', linewidth=3, edgecolors='yellow')
plt.title('Scatter Plot between Culmen Depth (mm) and Body Mass (g)')
plt.xlabel('Culmen Depth (mm)')
plt.ylabel('Body Mass (g)')
plt.show()

# Creating Pair plot between all features in the dataset
sns.pairplot(df, hue='Species')
plt.title('Pair Plot between all features in the dataset')
plt.show()

# Creating an Area Graph between CUlmen Length (mm) and Body mass
df.plot(x='Culmen Length (mm)',y='Body Mass (g)',kind='area', color='purple')
plt.title('Area Graph between Culmen Length (mm) and Body Mass (g)')
plt.xlabel('Culmen Length (mm)')
plt.ylabel('Body Mass (g)')
plt.show()
