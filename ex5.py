def determine_season():
    month = input("Enter the month (Jan - Dec): ").capitalize()
    try:
        day = int(input("Enter the day of the month: "))
    except ValueError:
        print("Invalid day.")
        return

    if month in ["Jan", "Feb"]:
        season = "Winter"
    elif month == "Mar":
        season = "Winter" if day <= 19 else "Spring"
    elif month in ["Apr", "May"]:
        season = "Spring"
    elif month == "Jun":
        season = "Spring" if day <= 20 else "Summer"
    elif month in ["Jul", "Aug"]:
        season = "Summer"
    elif month == "Sep":
        season = "Summer" if day <= 21 else "Fall"
    elif month in ["Oct", "Nov"]:
        season = "Fall"
    elif month == "Dec":
        season = "Fall" if day <= 20 else "Winter"
    else:
        print("Invalid month.")
        return

    print(f"{month} {day} is in {season}.")

determine_season()