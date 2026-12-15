import pandas as pd

data = {
    "name": ["Alice", "Bob", "Charlie", "Diana", "Thiago", "James"],
    "age": [25, 30, 35, 28, 40, 37],
    "city": ["Lisbon", "Porto", "Berlin", "Madrid", "Lisbon", "London"],
    "salary": [3000, 4000, 5000, 3500, 3600, 2800]
}

df = pd.DataFrame(data)
#     pd.DataFrame() takes a dictionary where each key becomes a column name and each list 
# becomes that column's values. 
#     Lists must be the same length. 
#     Pandas auto-assigns a numeric index (0, 1, 2, 3…) to rows.
    
print("\n=== Full DataFrame ===")
print(df)

# 2. View basic info
print("\n=== First 2 rows ===")
print(df.head(2))
#     Returns the first n rows (default n=5).
#     Useful for a quick peek at large tables without loading everything into view.

# 2.1. Last 2 rows
print("\n=== Last 2 rows ===")
print(df.tail(4))
#    Returns the last n rows (default n=5).
#    Useful for quickly checking the end of a DataFrame.


print("\n=== Summary statistics ===")
print(df.describe())


# 3. Select a single column
print("\n=== Names ===")
print(df["name"])
#     Returns a Series of values from the specified column.

# 4. Filter rows (people older than 28)
print("\n=== People older than 28 ===")
print(df[df["age"] > 28])
#     Filtering conditions can be applied to the DataFrame to return 
# only rows that meet the criteria.

# 5. Filter with multiple conditions
print("\n=== People in Lisbon with salary > 3000 ===")
print(df[(df["city"] == "Lisbon") & (df["salary"] > 3000)])
#    Multiple conditions can be combined using & (and) or | (or).

# 6. Add a new column
df["age_next_year"] = df["age"] + 1
#   New columns can be created by performing operations on existing columns.

# 7. Group and aggregate
print("\n=== Average salary by city ===")
print(df.groupby("city")["salary"].mean())
#    Group by a column and apply an aggregation function (like mean, sum, count)
#  to another column.

# 8. Sort
print("\n=== Sorted by salary (descending) ===")
print(df.sort_values("salary", ascending=False))
#    Sort the DataFrame by one or more columns, either ascending or descending.import pandas as pd

data = {
    "name": ["Alice", "Bob", "Charlie", "Diana", "Thiago", "James"],
    "age": [25, 30, 35, 28, 40, 37],
    "city": ["Lisbon", "Porto", "Berlin", "Madrid", "Lisbon", "London"],
    "salary": [3000, 4000, 5000, 3500, 3600, 2800]
}

df = pd.DataFrame(data)
#     pd.DataFrame() takes a dictionary where each key becomes a column name and each list 
# becomes that column's values. 
#     Lists must be the same length. 
#     Pandas auto-assigns a numeric index (0, 1, 2, 3…) to rows.
    
print("\n=== Full DataFrame ===")
print(df)

# 2. View basic info
print("\n=== First 2 rows ===")
print(df.head(2))
#     Returns the first n rows (default n=5).
#     Useful for a quick peek at large tables without loading everything into view.

print("\n=== Summary statistics ===")
print(df.describe())
#   Returns summary statistics for numeric columns, including count, mean, std, min, max, and quartiles.
# Row	Meaning	                    How it's computed
# count	Number of non-null values	Counts only existing values (ignores NaN)
# mean	Average	                    Sum ÷ count
# std	Standard deviation	        Measures spread (sample std, ddof=1 by default)
# min	Smallest value	            Minimum
# 25%	First quartile (Q1)	        25% of values are below this
# 50%	Median (Q2)	                Middle value when sorted
# 75%	Third quartile (Q3)	        75% of values are below this
# max	Largest value	            Maximum


# 3. Select a single column
print("\n=== Names ===")
print(df["name"])
#     Returns a Series of values from the specified column.

# 4. Filter rows (people older than 28)
print("\n=== People older than 28 ===")
print(df[df["age"] > 28])
#     Filtering conditions can be applied to the DataFrame to return 
# only rows that meet the criteria.

# 5. Filter with multiple conditions
print("\n=== People in Lisbon with salary > 3000 ===")
print(df[(df["city"] == "Lisbon") & (df["salary"] > 3000)])
#    Multiple conditions can be combined using & (and) or | (or).

# 6. Add a new column
df["age_next_year"] = df["age"] + 1
#   New columns can be created by performing operations on existing columns.

# 7. Group and aggregate
print("\n=== Average salary by city - Descending ===")
print(df.groupby("city")["salary"].mean().sort_values(ascending=False))
#    Group by a column and apply an aggregation function (like mean, sum, count)
#  to another column.

print("\n=== Average salary by city - Sorted by city name ===")
print(df.groupby("city")["salary"].mean().sort_index())


# 8. Sort
print("\n=== Sorted by salary (descending) ===")
print(df.sort_values("salary", ascending=False))

print("\n=== Sorted by name (ascending) ===")
print(df.sort_values("name", ascending=True))
#    Sort the DataFrame by one or more columns, either ascending or descending.