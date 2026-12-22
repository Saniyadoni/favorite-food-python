# Favourite Foods using List and Tuple

foods = ["Pizza", "Burger", "Dosa", "Ice Cream"]

foods.insert(2,"shorma")

prices = (100, 80, 40, 60)

print("My Favourite Foods:")

for food in foods:
    print(food)

print("\nFood Prices:", prices)

foods.append("Sandwich")

print("\nUpdated Food List:", foods)

print("Total Price:", sum(prices))
