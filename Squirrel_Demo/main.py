import pandas as pd

df = pd.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")

df1 = df[df["Primary Fur Color"] == "Gray"].count()
gray_squirrels = df1["Primary Fur Color"]

df2 = df[df["Primary Fur Color"] == "Black"].count()
black_squirrels = df2["Primary Fur Color"]

df3 = df[df["Primary Fur Color"] == "Cinnamon"].count()
red_squirrels = df3["Primary Fur Color"]

df_dict = {
    "S.No": [1, 2, 3],
    "Fur Color": ["Gray", "Red", "Black"],
    "Count": [gray_squirrels, red_squirrels, black_squirrels]
}

new_df = pd.DataFrame(df_dict)

new_df.to_csv("squirrel_count.csv")