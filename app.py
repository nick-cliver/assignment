print("Assignment Start")
meals = input("How many meals do you eat per day? ")

try:
    meals = float(meals)
except ValueError:
    print("Please enter a valid meal number")
    exit()
    
meals = float(meals)
weekly_meals = meals * 7
print(f"You consumed {weekly_meals} meals this week.")