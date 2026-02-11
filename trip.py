hotel=int(input("Enter the number of day for trip: "))
flight=input("Enter location of trip: ")
car=0
cost=hotel*5000
car=hotel*6000
if flight=='los ageneles':
    flight=10000
elif flight=='dehli':
    flight=8000
elif flight=='new york':
    flight=12000
else:
    flight=6000

print("Hotel cost = ", cost)
print("car cost = ", car)
print("Flight cost = ", flight)
print("Total cost = ", cost+car+int(flight))



