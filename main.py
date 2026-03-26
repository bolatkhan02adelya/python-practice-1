# a
customer_name = (str(input()))
item_name1 =(str(input()))
item_price1 =(float(input()))
item_name2 =(str(input()))
item_price2 =(float(input()))
people_number =(float(input()))
# b
subtotal = item_price1 + item_price2
tip = subtotal * 0.1
total = subtotal + tip
per_person = total / people_number
# c
print ("=" * 30)
print (" " * 8 + "CAFE BILL" + " " * 13)
print ("=" * 30)
print ("Customer : " + customer_name)
print ("Latte : " , item_price1 , "KZT")
print ("Cheesecake : " , item_price2 ,"KZT")
print ("-" * 30)
print ("Subtotal : " , subtotal , "KZT")
print ("Tip (10%) : " , tip , "KZT")
print ("Total : " , total , "KZT")
print ("Per person : " , per_person , "KZT")
print ("=" * 30)
# d
print("Tip included:" , tip > 0)
print("Bill over 5000 KZT:" , total > 5000)

