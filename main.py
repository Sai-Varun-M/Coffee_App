class Coffee:
    #initialize coffee with name and price
    def __init__(self,name,price):
        self.name=name
        self.price=price

class Order:
    #initialize order with empty list
    def __init__(self):
        self.items=[]
    
    #add coffee to order
    def add_items(self,coffee):
        self.items.append(coffee)
        print(f"Added {coffee.name} to your order.")

    #calculate total price
    def total(self):
        return sum(item.price for item in self.items)
    
    #show order summary
    def show_order(self):
        if not self.items:
            print("No items in order.")
            return
        print("\nYour Order:")
        for i, item in enumerate(self.items, 1):
            print(f"{i}.{item.name} - ₹{item.price}")
        print(f"Total: ₹{self.total()}\n")

    #handle checkout process
    def checkout(self):
        if not self.items:
            print("Your cart is empty.")
            return
        self.show_order()
        confirm=input("Proceed to checkout? (yes/no): ").strip().lower()
        if confirm=="yes":
            print("Order confirmed! Thank You.")
            self.items.clear()
        else:
            print("Checkout cancelled.")

# display menu and handle user input
def main():
    menu = [
        Coffee("Espresso", 200),
        Coffee("Latte", 350),
        Coffee("Cappuccino", 300),
        Coffee("Americano",200)
    ]

    order = Order()
    #User interaction
    while True:
        print("\n--- Coffee Meanu ---")
        for i, coffee in enumerate(menu,1):
            print(f"{i}. {coffee.name} - ₹{coffee.price}")
        print("5. View Order")
        print("6. Checkout")
        print("7. Exit")
        choice = input("Choose an option: ")
        if choice in ['1', '2', '3', '4']:
            order.add_items(menu[int(choice)-1])
        elif choice == '5':
            order.show_order()
        elif choice == '6':
            order.checkout()
        elif choice== '7':
            print("Thanks for visiting. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()