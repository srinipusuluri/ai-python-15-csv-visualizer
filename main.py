#!pip install pandas matplotlib  # remove comment to install in case you get an error
from google.colab import files  # Colab file upload
import pandas as pd  # External library for tabular data
import matplotlib.pyplot as plt  # External plotting library
uploaded = files.upload()  # Upload CSV
filename = next(iter(uploaded))  # Get uploaded filename
data = pd.read_csv(filename)  # Load CSV into a DataFrame
print(data.head())  # Show first five rows
column_name = input("Enter a numeric column name: ")  # Ask which column to chart
data[column_name].plot(kind="bar")  # Create bar chart
plt.title(column_name)  # Add chart title
plt.tight_layout()  # Adjust spacing
plt.show()  # Display chart
