menu_item = ["Taco", "Burrito", "Nachos", "Soft drinks"]
menu_prices = [2.99, 4.99, 3.75, 1.75]

def print_menu ():
    print("\nWelcome to Taco Palace, Please choose a menu item")
    print ("1. Taco")
    print("2. Burrito")
    print("3. Nachos")
    print("4. Soft Drinks")
    print("5. Quit")
def get_item(choices):
    if 1 <= choices <=4:
        return menu_item[choices - 1], menu_prices[choices-1]
    return None
def format_list (names):
    if not names:
        return "nothing"
    if len(names) == 1:
        return names[0]
    if len(names) == 2:
        return f"{names[0]} and {names[1]}"
    return ", ".join(names[:-1]) + f", and {names[-1]}"
print("Welcome to Taco Palace, please view the menu below and enter the number that represents your selection")
order = []
total = 0.0
selection = 0
while selection != 5:
    print_menu()
    user = input("Please select your to your delight:")
    if not user.isdigit():
        print("Enter a number 1-5. ")
        continue
    selection = int(user)
    if selection == 5:
        break
    item = get_item(selection)
    if item is None:
        print("Invalid user selection. Pick a number 1-5." )
        continue
    name, price = item
    print(f"You selected a {name}")
    order.append(name)
    total += price
print(f"\n You ordered {format_list(order)}. Your total is ${total:.2f}")

