import pandas as pd
import matplotlib.pyplot as plt

# Creating dataset
df = pd.read_csv('Penguins Data.csv')

# Finding details of it
print(df.info())

# Creating histogram based on Culmen Length (mm)
plt.hist(data=df, x='Culmen Length (mm)', bins=15, rwidth=0.95, color='red')
plt.title('Histogram based on Culmen Length (mm)')
plt.xlabel('Culmen Length (mm)')
plt.ylabel('Count')
plt.show()

# Creating histogram based on Culmen Depth (mm)
plt.hist(data=df, x='Culmen Depth (mm)', bins=10, rwidth=0.9, color='blue')
plt.title('Histogram based on Culmen Depth (mm)')
plt.xlabel('Culmen Length (mm)')
plt.ylabel('Frequency')
plt.show()

# Creating histogram based on Flipper Length (mm)
plt.hist(data=df, x='Flipper Length (mm)', bins=5, rwidth=1, color='yellow')
plt.title('Histogram based on Flipper Length (mm)')
plt.xlabel('Flipper Length (mm)')
plt.ylabel('Count')
plt.show()

# Creating histogram based on Body Mass (g)
plt.hist(data=df, x='Body Mass (g)', bins=20, rwidth=0.8, color='green')
plt.title('Histogram based on Body Mass (g)')
plt.xlabel('Body Mass (g)')
plt.ylabel('Frequency')
plt.show()