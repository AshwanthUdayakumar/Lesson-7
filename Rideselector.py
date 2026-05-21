ride_type = input("What type of ride do you want? (Car,Bike)")
if ride_type == "Car":
    print("There are 2 types of cars available:" \
    "1.Mazda" \
    "2.Honda")
    car_type = int(input("Which type of car do you want? (1 or 2)"))
    if car_type == 1:
        print("You have selected Mazda")
    elif car_type == 2:
        print("You have selected Honda")
    else:
        print("Invalid input")
elif ride_type == "Bike":
    print("There are 2 types of bikes available:" \
    "1.Scooty" \
    "2.Scooter")
    bike_type = int(input("Which type of bike do you want? (1 or 2)"))
    if bike_type == 1:
        print("You have selected Scooty")
    elif bike_type == 2:
        print("You have selected Scooter")
    else:
        print("Invalid input")
print("Thank you for using our service")