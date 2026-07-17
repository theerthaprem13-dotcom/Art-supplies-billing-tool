#Greet
def greet_customer():
    print("Welcome to Artist's Choice!")
    print("Get your colours,brushes,paper and much more!")

greet_customer()

#Price and items

price_per_item=float(input("Enter the price per item in dollars:"))
items_bought=int(input("Enter the number items:"))

#Claculate total

def calculate_total(price,items):
    total=price*items
    return total

total_cost=calculate_total(price_per_item,items_bought)

#Rounded total

rounded_total=round(total_cost,2)
print("Your total comes to:",rounded_total)

#Change

amount_paid=float(input("Enter amount paid(dollars):"))

def calculate_change(amount,total):
    change=amount-total
    return change

change_due=calculate_change(amount_paid,rounded_total)
rounded_change=round(change_due,2)

#Thank you message
def thank_you(items):
   if items>=5:
      return "You have chosen a lot of good choices!"
   else:
      print("Thank you for shopping at Artist's Choice!")

message=thank_you(items_bought)
print("*"*30)
#Reciept
print("")
print("----------Bill----------")
print("Price per item:",price_per_item)
print("Items bought:",items_bought)
print("Total cost:",rounded_total)
print("Amount paid",amount_paid)
print("Change due",rounded_change)
print(message)
print("-------------------------")

