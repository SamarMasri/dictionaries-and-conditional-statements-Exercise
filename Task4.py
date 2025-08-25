fruit_prices={"Apple":10.0,"Cherry":15.0,"Mango":13.0,"WaterMelon":6.0,"Grapes": 20.0}

fruit_name=input("Enter the fruit name: ")
if fruit_name in fruit_prices:
    print(f"peice={fruit_name} is {fruit_prices[fruit_name]}")
else:
    print("Sorry, this fruit is not available.")
    

