def calculate_subtotal(quantity,price):
    return quantity*price
def calculate_discount(total):
    if total>3000:
        return total*0.10
    return 0
def calculate_gst(amount):
    return amount*0.05
def display_bill(cart):
    print("\n -------------BILL DETAILS--------------")
    total=0
    for item in cart:
        name,quantity,price = item
        subtotal = calculate_subtotal(quantity,price)
        total+=subtotal
        print(f"{name}-cost:{subtotal}")
    discount=calculate_discount(total)
    amount_after_discount=total-discount
    gst=calculate_gst(amount_after_discount)
    final_total=amount_after_discount+gst
    print("\n subtotal:",total)
    print("\n Discount:",discount)
    print("\n GST:",gst)
    print("\n----------------------------")
    print("Total Bill Amount:",final_total)
    print("\n----------------------------")
cart=[]
n=int(input("Enter the items:"))
for i in range(n):
    name=input("Enter the item name:")
    quantity=int(input("Enter the quantity:"))
    price=float(input("Enter the price per unit:"))
    cart.append((name,quantity,price))
display_bill(cart)
