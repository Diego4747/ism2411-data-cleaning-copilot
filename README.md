Data cleaning script

How to use it

Install python and pandas
Put your raw CSV file in the data/raw folder
Run this command

python src/data_cleaning.py

The cleaned file will appear in data/processed

What the script cleans
makes all column names simple and lowercase
removes empty rows
removes rows with negative numbers
gets rid of extra spaces in text columns