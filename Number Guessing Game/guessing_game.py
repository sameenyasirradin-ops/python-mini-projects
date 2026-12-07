import random

secret = random.randint(1, 100)
max_chances = 7

your_guess = 0
count = 0

print("I'm thinking of a number between 1 and 100. You have", max_chances, "chances.")

while your_guess != secret:
    your_guess = int(input("Your guess: "))
    count = count + 1

    if your_guess < secret:
        print("Too low!")
    elif your_guess > secret:
        print("Too high!")
    else:
        print("🎉 Yup, you guessed it right in", count, "tries!")
        break

    if count == max_chances:
        print("Sorry, no more chances left. It was", secret)
        break

    print("You have", max_chances - count, "chances left")