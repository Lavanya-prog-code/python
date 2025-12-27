total_seconds=3700
hours=total_seconds//3600
minutes=(total_seconds%3600)//60
seconds=total_seconds%60
print(f"{hours}h{minutes}m{seconds}s")

price1=50
quantity1=1
price2=40
quantity2=3
subtotal=(price1*quantity1)+(price2*quantity2)
tax=subtotal*0.18
total=subtotal+tax
print("subtotal",subtotal)
print("tax",tax)
print("total",total)


import math
r=8
area=2 * math.pi*r
perimeter= math.pi * r**2
print(area)
print(perimeter)


celsius=35
fahrenheit=celsius*9/5+32
print(celsius)
print(fahrenheit)