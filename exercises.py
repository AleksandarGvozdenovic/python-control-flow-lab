=========================1========================
def check_letter():
    letter = input("Enter a letter: ").strip()
    if len(letter) != 1 or not letter.isalpha():
        print("Invalid input. Please enter a single alphabetical letter.")
        return
    vowels = "aeiouAEIOU"
    if letter in vowels:
        print(f"The letter {letter} is a vowel.")
    else:
        print(f"The letter {letter} is a consonant.")
=========================2========================
def check_voting_eligibility():
    age_input = input("Please enter your age: ")
    try:
        age = int(age_input)
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return
    if age < 0:
        print("Age cannot be negative.")
        return
    if age >= 18:
        print("You are eligible to vote.")
    else:
        print("You are not old enough to vote.")
=========================3========================
def calculate_dog_years():
    age_input = input("Input a dog's age: ")
    try:
        age = int(age_input)
    except ValueError:
        print("Invalid input. Please enter a number.")
        return
    if age < 0:
        print("Age cannot be negative.")
        return
    if age <= 2:
        dog_years = age * 10
    else:
        dog_years = 2 * 10 + (age - 2) * 7
    print(f"The dog's age in dog years is {dog_years}.")
=========================4========================
def weather_advice():
    cold = input("Is it cold? (yes/no): ").strip().lower()
    raining = input("Is it raining? (yes/no): ").strip().lower()
    is_cold = cold == "yes"
    is_raining = raining == "yes"
    if is_cold and is_raining:
        print("Wear a waterproof coat.")
    elif is_cold and not is_raining:
        print("Wear a warm coat.")
    elif not is_cold and is_raining:
        print("Carry an umbrella.")
    else:
        print("Wear light clothing.")
=========================5========================
def determine_season():
    month = input("Enter the month of the year (Jan - Dec): ").strip().title()
    day_input = input("Enter the day of the month: ")
    try:
        day = int(day_input)
    except ValueError:
        print("Invalid day input.")
        return
    if day < 1 or day > 31:
        print("Invalid day.")
        return
    if month in ("Jan", "Feb"):
        season = "Winter"
    elif month == "Dec":
        season = "Winter"
    elif month == "Mar":
        season = "Winter" if day <= 19 else "Spring"
    elif month in ("Apr", "May"):
        season = "Spring"
    elif month == "Jun":
        season = "Spring" if day <= 20 else "Summer"
    elif month in ("Jul", "Aug"):
        season = "Summer"
    elif month == "Sep":
        season = "Summer" if day <= 21 else "Fall"
    elif month in ("Oct", "Nov"):
        season = "Fall"
    else:
        print("Invalid month.")
        return
    print(f"{month} {day} is in {season}.")


