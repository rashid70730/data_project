import pandas as pd
import numpy as np
import matplotlib.pyplot as plt



df = pd.read_csv('Cars Dataset.csv')

#load the dataset
#print(df)

# Display the first few rows of the dataframe
#print(df.head())

#display the last few rows of the dataframe
#print(df.tail())



# print(df.info())

# Display the shape of the dataframe
# print("Shape of the dataframe:", df.shape)

# print(df.describe())

# Display the data types of each column
# print("Data types of each column:")
# print(df.dtypes)   

# Display the number of unique values in each column
# print("Number of unique values in each column:")
# print(df.nunique())

# Display the number of rows and columns in the dataframe
# print("Number of rows and columns in the dataframe:", df.shape)

# Display the column names
# print("Column names in the dataframe:")
# print(df.columns.tolist())

#display the number of null values in each column
# print("Number of null values in each column:")
# print(df.isnull().sum())


# size of the dataset
# print("Size of the dataset:", df.size)

# duplicates = df.duplicated()
# print(duplicates)

# print("Number of duplicate rows in the dataset:", duplicates.sum())


# #drop duplicates
# df.drop_duplicates(inplace=True)   
# print("Number of duplicate rows after dropping:", df.duplicated().sum())

#drop missing values
# df.dropna(inplace=True)
# print("Number of rows after dropping missing values:", df.shape[0])


#print(df.columns)


#df_no_duplicates_specific_cols = df.drop_duplicates(subset=['Engines', 'HorsePower','Cars Prices'])
#print('DataFrame after removing duplicates based on engines and HorsePower:')
#print(df_no_duplicates_specific_cols)


# Save the cleaned DataFrame to a new CSV file
#df_no_duplicates_specific_cols.to_csv('Cleaned_Cars_Dataset.csv', index=False)
#print("Cleaned DataFrame saved to 'Cleaned_Cars_Dataset.csv'.")

# Display the cleaned DataFrame
#print(df_no_duplicates_specific_cols.head())

# line plot
# plt.figure(figsize=(10, 6))
# plt.plot(df['Engines'], df['Seats'], marker='o', linestyle='-', color='b')
# plt.title('Engines vs Seats')
# plt.xlabel('Seats')
# plt.ylabel('Engines')
# plt.grid()
# plt.show()      




#bar chart
# plt.figure(figsize=(10, 6))
# df['Engines'].value_counts().plot(kind='bar', color='skyblue')
# plt.title('Count of Cars by Engine Type')
# plt.xlabel('Engine Type')
# plt.ylabel('Count')
# plt.xticks(rotation=45)             
     

#scatter plot
# plt.figure(figsize=(10, 6))
# plt.scatter(df['Company Names'], df['Fuel Types'], alpha=0.5, color='orange')
# plt.title('Scatter Plot of Company Names vs Fuel Types')
# plt.xlabel('Fuel Types')
# plt.ylabel('Company Names')
# plt.xticks(rotation=45)
# plt.grid()  
# plt.show()



# numeric_columns = df.select_dtypes(include=['int64', 'float64']).columns
# categorical_columns = df.select_dtypes(include=['object']).columns
# print("Numeric columns:", numeric_columns)
# print("Categorical columns:", categorical_columns)


# Display the first few rows of the DataFrame   
print(df.head())



