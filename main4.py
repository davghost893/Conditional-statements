wallet_amount = int(input("Please enter the amount: "))
product_price= int(input("Please enter the product price: "))

if(wallet_amount > product_price):
    print("Purchase successfull!!!")
    print("Balance wallet money: ", wallet_amount - product_price)
else:
    print("Not enough money to buy this!!")