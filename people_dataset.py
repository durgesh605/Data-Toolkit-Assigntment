import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =====================================================
# Question 1:
# Demonstrate three different methods for creating
# identical 2D arrays in NumPy. Provide the code for
# each method and the final output after each method.
# =====================================================

import numpy as np


# -------------------------
# Method 1: Using np.array()
# -------------------------
arr1 = np.array([[1, 2, 3],
                 [4, 5, 6]])

print("Method 1 Output:")
print(arr1)


# ----------------------------
# Method 2: Using np.asarray()
# ----------------------------
arr2 = np.asarray([[1, 2, 3],
                    [4, 5, 6]])

print("\nMethod 2 Output:")
print(arr2)


# -----------------------------------
# Method 3: Using np.zeros() + assign
# -----------------------------------
arr3 = np.zeros((2, 3), dtype=int)
arr3[:] = [[1, 2, 3],
           [4, 5, 6]]

print("\nMethod 3 Output:")
print(arr3)


"""
Insights:
All three methods create the same 2D array with identical values.
np.array() and np.asarray() directly convert the given data into arrays.
np.zeros() first creates an empty array which is then filled with values.
Different methods can be used depending on how the data is available.
"""
# =====================================================
# Question 2:
# Using the NumPy function, generate an array of
# 100 evenly spaced numbers between 1 and 10 and
# reshape that 1D array into a 2D array.
# =====================================================

# Generate 100 evenly spaced numbers between 1 and 10
arr_1d = np.linspace(1, 10, 100)

# Reshape the 1D array into a 2D array (10 x 10)
arr_2d = arr_1d.reshape(10, 10)

print("1D Array:")
print(arr_1d)

print("\n2D Reshaped Array:")
print(arr_2d)


"""
Insights:
The linspace() function was used to generate evenly
spaced values between 1 and 10.
The 1D array was reshaped into a 2D array using reshape().
This helps in organizing data into a matrix form.
"""
#=====================================================
# Question 3:
# Explain the following terms:
# 1) Difference between np.array, np.asarray and np.asanyarray
# 2) Difference between Deep copy and Shallow copy
# =====================================================
"""
1) Difference between np.array, np.asarray and np.asanyarray:

- np.array():
  It always creates a new NumPy array.
  Even if the input is already an array, a copy is made.

- np.asarray():
  It converts the input into a NumPy array.
  If the input is already an array, no copy is created.

- np.asanyarray():
  It works like np.asarray(), but it keeps array subclasses
  such as matrix or masked array unchanged.


2) Difference between Deep copy and Shallow copy:

- Shallow copy:
  It shares the same data with the original array.
  Any change in one array may affect the other.

- Deep copy:
  It creates a completely separate copy of the data.
  Changes in one array do not affect the other.
"""
# =====================================================
# Question 4:
# Generate a 3x3 array with random floating-point
# numbers between 5 and 20. Then, round each number
# in the array to 2 decimal places.
# =====================================================


# Generate a 3x3 array with random floats between 5 and 20
random_array = np.random.uniform(5, 20, (3, 3))

# Round the values to 2 decimal places
rounded_array = np.round(random_array, 2)

print("Original Array:")
print(random_array)

print("\nRounded Array (2 decimal places):")
print(rounded_array)


"""
Insights:
Random floating-point values were generated between 5 and 20.
The uniform() function helps in getting values within a fixed range.
Rounding the values makes the data easier to read and analyze.
"""
# =====================================================
# Question 5:
# Create a NumPy array with random integers between
# 1 and 10 of shape (5, 6). After creating the array
# perform the following operations:
# a) Extract all even integers from the array.
# b) Extract all odd integers from the array.
# =====================================================


# Create a (5, 6) array with random integers between 1 and 10
array_5x6 = np.random.randint(1, 11, (5, 6))

print("Original Array:")
print(array_5x6)

# Extract even integers
even_numbers = array_5x6[array_5x6 % 2 == 0]

# Extract odd integers
odd_numbers = array_5x6[array_5x6 % 2 != 0]

print("\nEven Numbers:")
print(even_numbers)

print("\nOdd Numbers:")
print(odd_numbers)


"""
Insights:
A 5x6 array was created using random integers between 1 and 10.
Modulo operation (%) was used to check even and odd values.
This method makes it easy to filter elements based on conditions.
"""
# =====================================================
# Question 6:
# Create a 3D NumPy array of shape (3, 3, 3) containing
# random integers between 1 and 10. Perform the following:
# a) Find the indices of the maximum values along each
#    depth level (third axis).
# b) Perform element-wise multiplication between two arrays.
# =====================================================

# Create a 3D array with random integers between 1 and 10
array_3d = np.random.randint(1, 11, (3, 3, 3))

print("3D Array:")
print(array_3d)

# a) Indices of maximum values along the third axis
max_indices = np.argmax(array_3d, axis=2)

print("\nIndices of maximum values along depth (axis=2):")
print(max_indices)

# b) Element-wise multiplication (array with itself)
multiplied_array = array_3d * array_3d

print("\nElement-wise multiplied array:")
print(multiplied_array)


"""
Insights:
A 3D array was created using random integers.
argmax() along the third axis gives the position of the
maximum value at each depth level.
Element-wise multiplication multiplies corresponding
elements of the arrays.
"""
# =====================================================
# Question 7:
# Clean and transform the 'Phone' column in the sample
# dataset to remove non-numeric characters and convert
# it to a numeric data type. Also display the table
# attributes and data types of each column.
# =====================================================

# Read CSV file (People Dataset)
df = pd.read_csv("data.csv")

# Display data type before cleaning
print("Phone column type BEFORE cleaning:")
print(df['Phone'].dtype)

# Remove non-numeric characters from Phone column
df['Phone'] = (
    df['Phone']
    .astype(str)
    .str.replace(r'\D+', '', regex=True)
)

# Convert Phone column to numeric
df['Phone'] = pd.to_numeric(df['Phone'], errors='coerce')

# Display data type after cleaning
print("\nPhone column type AFTER cleaning:")
print(df['Phone'].dtype)

# Display table attributes and data types
print("\nDataFrame Information:")
print(df.info())


"""
Insights:
The Phone column contained characters like spaces,
brackets and special symbols.
These were removed to keep only numeric values.
After cleaning, the Phone column was converted into
a numeric data type which makes the data easier to use.
The info() output shows the updated structure of the dataset.
"""
# =====================================================
# Question 8:
# Perform the following tasks using the People Dataset:
# a) Read the 'data.csv' file using pandas, skipping the first 50 rows.
# b) Only read the columns: 'Last Name', 'Gender', 'Email', 'Phone', 'Salary'.
# c) Display the first 10 rows of the filtered dataset.
# d) Extract the 'Salary' column as a Series and display its last 5 values.
# =====================================================

import pandas as pd

# a) Read CSV while keeping header and skipping first 50 data rows
df = pd.read_csv("data.csv", skiprows=range(1, 51))

# b) Select only required columns
columns_required = ['Last Name', 'Gender', 'Email', 'Phone', 'Salary']
df_filtered = df[columns_required]

# c) Display first 10 rows
print("First 10 rows of the filtered dataset:")
print(df_filtered.head(10))

# d) Extract Salary column as a Series and display last 5 values
salary_series = df_filtered['Salary']
print("\nLast 5 values of the Salary column:")
print(salary_series.tail(5))


"""
Insights:
The CSV file was read while skipping the first 50 rows of data.
Only the required columns were selected to keep the dataset focused.
Displaying the first 10 rows helps verify the filtered data.
The Salary column was extracted as a Series to view recent values.
"""
# =====================================================
# Question 9:
# Filter and select rows from the People Dataset where:
# - 'Last Name' contains the name 'Duke'
# - 'Gender' contains the word 'Female'
# - 'Salary' is less than 85000
# =====================================================

# Read CSV file (People Dataset)
df = pd.read_csv("data.csv")

# Apply filtering conditions
filtered_df = df[
    (df['Last Name'].str.contains('Duke', case=False, na=False)) &
    (df['Gender'].str.contains('Female', case=False, na=False)) &
    (df['Salary'] < 85000)
]

# Display the filtered result
print("Filtered Data:")
print(filtered_df)


"""
Insights:
Multiple conditions were applied together to filter the dataset.
Only records matching all given criteria were selected.
This method helps in extracting specific and relevant information
from a large dataset.
"""
# =====================================================
# Question 10:
# Create a 7x5 DataFrame in Pandas using a Series
# generated from 35 random integers between 1 to 6.
# =====================================================
# Create a Series of 35 random integers between 1 and 6
random_series = pd.Series(np.random.randint(1, 7, 35))

# Reshape the Series into a 7x5 DataFrame
df_7x5 = pd.DataFrame(random_series.values.reshape(7, 5))

print("7x5 DataFrame:")
print(df_7x5)


"""
Insights:
A Series of random integers was first created using NumPy.
The values were then reshaped into a 7x5 structure.
This shows how a one-dimensional Series can be converted
into a DataFrame for better data organization.
"""
# =====================================================
# Question 11:
# Create two different Series, each of length 50:
# a) First Series with random numbers between 10 and 50
# b) Second Series with random numbers between 100 and 1000
# c) Join both Series into a DataFrame and name the
#    columns as 'col1' and 'col2'
# =====================================================

# Create first Series
series_one = pd.Series(np.random.randint(10, 51, 50))

# Create second Series
series_two = pd.Series(np.random.randint(100, 1001, 50))

# Combine both Series into a DataFrame
df_combined = pd.DataFrame({
    'col1': series_one,
    'col2': series_two
})

print(df_combined.head())


"""
Insights:
Two Series with different value ranges were created.
Both Series were combined column-wise into a DataFrame.
Renaming columns makes the data easier to understand.
"""
# =====================================================
# Question 12:
# Perform the following operations using the People Dataset:
# a) Delete the 'Email', 'Phone', and 'Date of birth' columns.
# b) Delete the rows containing any missing values.
# c) Print the final output.
# =====================================================

# Read the CSV file
df = pd.read_csv("data.csv")

# a) Delete specific columns
df_updated = df.drop(columns=['Email', 'Phone', 'Date of birth'])

# b) Remove rows with any missing values
df_updated = df_updated.dropna()

# c) Print the final output
print("Final cleaned dataset:")
print(df_updated)


"""
Insights:
Unnecessary columns were removed from the dataset.
Rows with missing values were deleted to keep the data clean.
The final output shows a refined dataset ready for analysis.
"""
# =====================================================
# Question 13:
# Create two NumPy arrays x and y, each containing
# 100 random float values between 0 and 1.
# Perform the following tasks using Matplotlib:
# a) Create a scatter plot with red color and 'o' marker.
# b) Add a horizontal line at y = 0.5 with dashed style.
# c) Add a vertical line at x = 0.5 with dotted style.
# d) Label the x-axis as 'X-axis' and y-axis as 'Y-axis'.
# e) Set the title as 'Advanced Scatter Plot of Random Values'.
# f) Display a legend for all plotted elements.
# =====================================================

# Create random arrays
x = np.random.rand(100)
y = np.random.rand(100)

# Scatter plot
plt.scatter(x, y, color='red', marker='o', label='Random Points')

# Horizontal and vertical reference lines
plt.axhline(y=0.5, linestyle='--', label='y = 0.5')
plt.axvline(x=0.5, linestyle=':', label='x = 0.5')

# Labels and title
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Advanced Scatter Plot of Random Values')

# Legend
plt.legend()

# Show plot
plt.show()


"""
Insights:
Random x and y values were plotted using a scatter plot.
Reference lines at x = 0.5 and y = 0.5 help in comparison.
Labels, title, and legend make the plot easier to understand.
"""
# =====================================================
# Question 14:
# Create a time-series dataset in a Pandas DataFrame
# with columns: 'Date', 'Temperature', 'Humidity'.
# Perform the following using Matplotlib:
# a) Plot Temperature and Humidity on the same plot
#    with different y-axes.
# b) Label the x-axis as 'Date'.
# c) Set the title as 'Temperature and Humidity Over Time'.
# =====================================================

# Create a time-series dataset
dates = pd.date_range(start='2024-01-01', periods=10, freq='D')
temperature = np.random.randint(20, 35, 10)
humidity = np.random.randint(40, 80, 10)

df_time = pd.DataFrame({
    'Date': dates,
    'Temperature': temperature,
    'Humidity': humidity
})

# Plot with two y-axes
fig, ax1 = plt.subplots()

ax1.plot(df_time['Date'], df_time['Temperature'], color='red', label='Temperature')
ax1.set_ylabel('Temperature')
ax1.set_xlabel('Date')

ax2 = ax1.twinx()
ax2.plot(df_time['Date'], df_time['Humidity'], color='blue', label='Humidity')
ax2.set_ylabel('Humidity')

plt.title('Temperature and Humidity Over Time')
plt.show()


"""
Insights:
A time-series DataFrame was created using dates.
Two y-axes were used to display Temperature and Humidity together.
This helps in comparing both variables over the same time period.
"""
# =====================================================
# Question 15:
# Create a NumPy array containing 1000 samples from a
# normal distribution. Perform the following using Matplotlib:
# a) Plot a histogram of the data with 30 bins.
# b) Overlay a line plot representing the normal
#    distribution's probability density function (PDF).
# c) Label the x-axis as 'Value' and y-axis as 'Frequency/Probability'.
# d) Set the title as 'Histogram with PDF Overlay'.
# =====================================================

# Generate 1000 samples from a normal distribution
data = np.random.normal(0, 1, 1000)

# Plot histogram
plt.hist(data, bins=30, density=True, alpha=0.6, label='Histogram')

# Calculate PDF values
mean = np.mean(data)
std = np.std(data)
x = np.linspace(min(data), max(data), 100)

pdf = (1 / (std * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x - mean) / std) ** 2)

# Plot PDF line
plt.plot(x, pdf, color='red', label='PDF')

# Labels and title
plt.xlabel('Value')
plt.ylabel('Frequency/Probability')
plt.title('Histogram with PDF Overlay')
plt.legend()

# Show plot
plt.show()


"""
Insights:
Random data was generated using a normal distribution.
The histogram shows how the values are distributed.
The PDF line helps in understanding the overall pattern
of the normal distribution.
"""
# =====================================================
# Question 16:
# Create a Seaborn scatter plot using two random arrays.
# Color the points based on their position in different
# quadrants, add a legend, label the axes, and set the
# title as 'Quadrant-wise Scatter Plot'.
# =====================================================

# Generate random data
x = np.random.randn(100)
y = np.random.randn(100)

# Create a DataFrame for Seaborn
df_quad = pd.DataFrame({'x': x, 'y': y})

# Assign quadrant labels
def get_quadrant(row):
    if row['x'] >= 0 and row['y'] >= 0:
        return 'Q1'
    elif row['x'] < 0 and row['y'] >= 0:
        return 'Q2'
    elif row['x'] < 0 and row['y'] < 0:
        return 'Q3'
    else:
        return 'Q4'

df_quad['Quadrant'] = df_quad.apply(get_quadrant, axis=1)

# Scatter plot using Seaborn
sns.scatterplot(data=df_quad, x='x', y='y', hue='Quadrant')

# Labels and title
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Quadrant-wise Scatter Plot')

plt.show()


"""
Insights:
Random values were plotted using a scatter plot.
Points were divided into four quadrants based on their position.
Using different colors makes it easy to identify each quadrant.
"""
# =====================================================
# =====================================================
# Question 17:
# Create a sine wave using Bokeh and display it.
# =====================================================

from bokeh.plotting import figure, output_file, show

# Generate x values and sine wave
x = np.linspace(0, 4 * np.pi, 100)
y = np.sin(x)

# Set output file
output_file("sine_wave.html")

# Create Bokeh figure
p = figure(
    title="Sine Wave using Bokeh",
    x_axis_label="X",
    y_axis_label="sin(X)"
)

# Plot sine wave
p.line(x, y, line_width=2)

# Display the plot
show(p)


"""
Insights:
Sine wave values were generated using NumPy.
Bokeh was used to create an interactive line plot.
The output is displayed in an HTML file which opens in the browser.
"""
# =====================================================
# Question 18:
# Create an interactive scatter plot using Plotly.
# =====================================================

import plotly.express as px

# Create sample data
x = np.random.rand(100)
y = np.random.rand(100)

df_plotly = pd.DataFrame({
    'X': x,
    'Y': y
})

# Create interactive scatter plot
fig = px.scatter(
    df_plotly,
    x='X',
    y='Y',
    title='Interactive Scatter Plot using Plotly'
)

# Show the plot
fig.show()


"""
Insights:
Random values were used to create a scatter plot.
Plotly provides interactive features like zoom and hover.
This makes data exploration easier compared to static plots.
"""
# =====================================================
# Question 19:
# Create an interactive line plot using Plotly
# to visualize a sine wave.
# =====================================================

import plotly.express as px

# Generate data for sine wave
x = np.linspace(0, 4 * np.pi, 100)
y = np.sin(x)

df_sine = pd.DataFrame({
    'X': x,
    'Sine Value': y
})

# Create interactive line plot
fig = px.line(
    df_sine,
    x='X',
    y='Sine Value',
    title='Interactive Sine Wave using Plotly'
)

# Show plot
fig.show()


"""
Insights:
Sine wave values were generated using NumPy.
Plotly was used to create an interactive line plot.
Users can zoom and hover over the graph to see values.
"""
# =====================================================
# Question 20:
# Using Plotly, create a basic line plot of a randomly
# generated dataset, label the axes, and set the title
# as 'Simple Line Plot'.
# =====================================================

import plotly.express as px

# Generate random data
x = np.arange(1, 21)
y = np.random.rand(20)

df_line = pd.DataFrame({
    'X': x,
    'Y': y
})

# Create basic line plot
fig = px.line(
    df_line,
    x='X',
    y='Y',
    title='Simple Line Plot'
)

# Label axes
fig.update_xaxes(title_text='X-axis')
fig.update_yaxes(title_text='Y-axis')

# Show plot
fig.show()


"""
Insights:
A random dataset was generated for the line plot.
Plotly was used to create a simple interactive line graph.
Axis labels and title help in understanding the plot clearly.
"""
# =====================================================
# Question 21:
# Using Plotly, create an interactive pie chart of
# randomly generated data, add labels and percentages,
# and set the title as 'Interactive Pie Chart'.
# =====================================================

import plotly.express as px

# Generate random data
labels = ['A', 'B', 'C', 'D']
values = np.random.randint(10, 100, 4)

df_pie = pd.DataFrame({
    'Category': labels,
    'Value': values
})

# Create interactive pie chart
fig = px.pie(
    df_pie,
    names='Category',
    values='Value',
    title='Interactive Pie Chart'
)

# Show percentages on the chart
fig.update_traces(textinfo='percent+label')

# Display the chart
fig.show()


"""
Insights:
Random values were used to create the pie chart.
Plotly provides interactive features like hover and selection.
Percentages help in understanding the contribution of each category.
"""
