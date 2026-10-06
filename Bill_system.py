print("----- RESTAURANT MENU -----")
print("1. Pizza - ₹150")
print("2. Burger - ₹100")
print("3. Pasta - ₹120")
print("4. Juice - ₹50")
choice = int(input("Enter your choice: "))
quantity = int(input("Enter quantity: "))
if choice == 1:
 item = "Pizza"
 price = 150
elif choice == 2:
 item = "Burger"
 price = 100
elif choice == 3:
 item = "Pasta"
 price = 120
elif choice == 4:
 item = "Juice"
 price = 50
else:
 print("Invalid choice")
 exit()
total = price * quantity
print("\n----- BILL -----")
print("Item:", item)
print("Quantity:", quantity)
print("Total: ₹", total)
print("Thank you for ordering!")
