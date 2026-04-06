def guess_number():
    target = 42
    max_attempts = 5

    for attempt in range(1, max_attempts + 1):
        try:
            guess = int(input("Guess a number between 1 and 100: "))

            # Validate range using NOT
            if not (1 <= guess <= 100):
                print("Please enter a number within range (1-100).")
                continue

            # Correct guess
            if guess == target:
                print("Congratulations, you guessed correctly!")
                return

            # Hint using AND / OR
            elif guess < target and guess >= 1:
                print("Guess is too low.")
            elif guess > target or guess > 100:
                print("Guess is too high.")

            # Last chance message
            if attempt == max_attempts:
                print("Last chance!")

        except ValueError:
            print("Invalid input. Please enter a number.")

    print("Sorry, you failed to guess the number in five attempts.")


# Call the function
guess_number()