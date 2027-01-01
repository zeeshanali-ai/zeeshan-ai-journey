price = int(input("Enter the original price of the item: "))

discount_percentage = int(input("Enter the discount percentage: "))

discount_amount = (discount_percentage / 100) * price

final_price = price - discount_amount

print("The discount amount is: ", discount_amount)

print("The final price of the item is: ", final_price)

