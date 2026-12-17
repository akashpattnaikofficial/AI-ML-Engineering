# import pandas as pd

# data  = [102,520,547,77]

# series = pd.Series(data, index = ["a","b","c","d"])
# series.loc["a"] = 2555
# print(series.loc["a"])

# print(series.iloc[2])

# print(series[series >= 200])

# import pandas as pd

# calories = {"day1": 1455, "day2": 1855, "day3": 2455}

# series = pd.Series(calories)
# series.loc["day1"] = 5222
# print(series.loc["day1"])

# print(series[series >=2000])


# import pandas as pd

# data = {
#     "Name": ["Akash", "Ayush", "Ramos"],
#     "Age": [25, 24, 28],
#     "City": ["Bhubaneswar", "Delhi", "Madrid"]
# }

# df = pd.DataFrame(data, index = ["emp1", "emp2", "emp3"])

# print(df.loc["emp1"])
# print(df.iloc[2])

# Add a new coloumn
# -------------------

# df["Job"] = ["cook", "police", "doctor"]

# Add a new coloumn
# -------------------
# new_row = pd.DataFrame([{"Name":"Sandy", "Age":"56", "City":"Bombay", "Job":"Nurse" },
#                         {"Name":"Sam", "Age":"16", "City":"Bihar", "Job":"Teacher"},
#                         {"Name":"Andy", "Age":"86", "City":"Kerla", "Job":"N/A"}], index=["emp4", "emp5", "emp6"])
# df = pd.concat([df,new_row])
# print(df)


# import pandas as pd

# df = pd.read_csv("pandas_practice_employees.csv", index_col="name") #same for json etc
# SELECTION BY COLOUM
# _________________________
# print(df.to_string())
# print(df["name"].to_string())
# print(df["age"].to_string())
# print(df["city"].to_string())
# print(df[["name", "age", "city"]].to_string())

# SELECTION BY ROW
# _________________________

# print(df.loc["Rohan":"Naveen", ["city","department"]])

# print(df.iloc[0:11:2].to_string())


# import pandas as pd

# df = pd.read_csv("pandas_practice_employees.csv", index_col="name")

# emp = input("Enter your name: ")

# try: 
#     print(df.loc[emp])
# except KeyError:
#     print("Bitch you not in the list")



