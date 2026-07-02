import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Customer": [
        "Aman", "Riya", "Rahul", "Sneha",
        "Karan", "Pooja", "Neha", "Arjun"
    ],
    "Food": [
        "Pizza", "Burger", "Pasta", "Pizza",
        "Sandwich", "Burger", "Pizza", "Pasta"
    ],
    "Category": [
        "Fast Food", "Fast Food", "Italian", "Fast Food",
        "Snacks", "Fast Food", "Fast Food", "Italian"
    ],
    "Price": [
        450, 250, 380, 520,
        180, 300, 480, 410
    ],
    "Quantity": [
        2, 3, 1, 4,
        5, 2, 3, 2
    ]
}

df = pd.DataFrame(data)

print("Restaurant Order Analysis")
print(df)

print("\nHead")
print(df.head())

print("\nTail")
print(df.tail())

print("\nInfo")
df.info()

print("\nDescribe")
print(df.describe())

df["Total Order"] = df["Price"] * df["Quantity"]

Highest_Order = df["Total Order"].max()
print("\nHighest Order:", Highest_Order)

Lowest_Order = df["Total Order"].min()
print("\nLowest Order:", Lowest_Order)

Most_Expensive = df.loc[df["Price"].idxmax()]
print("\nMost Expensive Food")
print(Most_Expensive)

Cheapest = df.loc[df["Price"].idxmin()]
print("\nCheapest Food")
print(Cheapest)

Pizza_Orders = df[df["Food"] == "Pizza"]
print("\nPizza Orders")
print(Pizza_Orders)

Fast_Food_Orders = df[df["Category"] == "Fast Food"]
print("\nFast Food Orders")
print(Fast_Food_Orders)

Total_Sales = df.groupby("Category")["Total Order"].sum()
print("\nCategory Wise Total Sales")
print(Total_Sales)

Average_Sales = df.groupby("Category")["Total Order"].mean()
print("\nCategory Wise Average Sales")
print(Average_Sales)

Total_Orders = df["Category"].value_counts()
print("\nNumber of Orders per Category")
print(Total_Orders)

print("\nPizza and Burger Orders")
print(df[df["Food"].isin(["Pizza", "Burger"])])

print("\nTop 3 Highest Orders")
print(df.nlargest(3, "Total Order"))

print("\nLowest 3 Orders")
print(df.nsmallest(3, "Total Order"))

df["GST"] = df["Total Order"] * 0.05

df["Final Bill"] = df["Total Order"] + df["GST"]

df["Percentage Contribution"] = (
    df["Final Bill"] / df["Final Bill"].sum()
) * 100

print("\nPercentage Contribution")
print(df[["Customer", "Percentage Contribution"]])

df = df.sort_values("Final Bill", ascending=False)

print("\nSorted Data")
print(df)

High_Buying_Customers = df[
    (df["Quantity"] > 2) &
    (df["Final Bill"] > 1000)
]

print("\nCustomers with Quantity >2 AND Final Bill >1000")
print(High_Buying_Customers)

plt.bar(df["Customer"], df["Final Bill"])
plt.title("Customer VS Final Bill")
plt.xlabel("Customer")
plt.ylabel("Final Bill")
plt.show()

Category_Sales = df.groupby("Category")["Final Bill"].sum()

plt.bar(Category_Sales.index, Category_Sales.values)
plt.title("Category VS Total Sales")
plt.xlabel("Category")
plt.ylabel("Final Bill")
plt.show()