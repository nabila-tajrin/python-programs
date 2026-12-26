# Decision making examples
var = 100
if var == 100:
    print("Value is 100")
print("Good bye!")

amount = 1000
if amount < 1000:
    discount = amount * 0.05
    print("Discount", discount)
else:
    discount = amount * 0.10
    print("Discount", discount)
print("Net payable:", amount - discount)
