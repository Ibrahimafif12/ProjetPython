import random 
print("Welcome to the Number Guessing Game!")
# Generate a random number between 1 and 100
number=random.randint(1,100)

for i in range(1,8):# For 7 guess
    while True:
        try:
            guess=int(input("Choice a number between 1 and 100: "))
            break
        except ValueError:
         print("Please enter a valid integer.")
        continue
    if guess ==number:
        print(f"Congratulations! You found the number in {i} attempts")
        break
    elif guess<number:
        print(f"the number {guess} is too low. Try again.")
    else:
        print(f"The number {guess} is too high. Try again.")
else:
        print(f"You have used up all your attempts . The correct number is {number}")     