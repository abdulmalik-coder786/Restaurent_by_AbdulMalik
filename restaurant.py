#Define the menu of the restaurant
menu = {
    '"pizza':50,
    "Burger":30,
    "Salad":35,
    "Coffee":80,
    "Pasta":70
}

order_total = 0
while True:
    print("Welcome to Python Restaurant")
    print("Pizza :Rs50\nBurger:Rs30\nSalad:Rs35\nCoffee:Rs80\nPasta:Rs80")
    print("Do You order Something?(Yes/No).")
    choice = input("Enter Your Choice ").strip().lower()
    if choice == "no":
        print("Take care Goodbye")
        break
    item_1 = input("Enter name of your item ")
    if item_1 in menu:
        order_total += menu[item_1]
        print(f"Your item {item_1} has been added to your order")

    else:
        print(f"Ordered item {item_1} is not available yet!")    

    another_order = input("Do you want add another order? Yes/No ").strip().lower()
    if another_order == "no":
        print(f"The total amount of items to pay is {order_total}")
        break
    item_2 = input("Enter your second item name ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"Item {item_2} is added to your order")

    else:
        print(f"Item {item_2} is not available yet!")
        print(f"Total amount of items to pay is {order_total}")



