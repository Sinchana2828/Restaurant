import sys


if len(sys.argv) == 5:
    name = sys.argv[1]
    items = float(sys.argv[2])
    tax = float(sys.argv[3])
    deliverycharge = float(sys.argv[4])

    print("Print user provided values")
else:
    name = "sinchana"
    items = 2
    tax = 10
    deliverycharge = 50

    print("User not provided values")


bill = items + tax + deliverycharge


print("enter name:", name)
print("items:", items)
print("enter tax:", tax)
print("enter deliverycharge:", deliverycharge)
print("Total Bill:", bill)


    
