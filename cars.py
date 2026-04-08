import time 
cars = ["Toyota", "Lexus", "Ford"]

print("Cars which you can buy: ")

for c in cars:
    print(c)
    
time.sleep(1.5)

print("Which car do you want to buy?") 
time.sleep(2)
car = input("I want to buy: ").strip()

while car not in cars: 
    print("We haven't this car. Try again.")
    car = input("I want to buy: ")
if car in cars:
    print("Okay, thank you for your order.")   
