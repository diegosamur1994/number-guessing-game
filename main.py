import random

# Set random number from 1 to 100
correct_number = random.randint(1, 100)
# Ask user input (guess)
while True:
    choice = input("Guess the number between 1 and 100: ")
    
    # Try to convert input to integer
    try:
        choice = int(choice)
    except ValueError:
        print("Invalid answer")
        continue
    
    # Check if number is in valid range (1-100)
    if choice < 1 or choice > 100:
        print("Invalid answer")
        continue
        
    # If correct congratulate and break
    if choice == correct_number:
        print("Congratulations! You guessed the number")
        break
    # If wrong print hint (lower or higher)
    elif choice < correct_number:
        print("Too low, try again!")
    elif choice > correct_number:
        print("Too high, try again!")
  
