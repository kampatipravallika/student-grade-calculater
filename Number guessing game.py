import random 
number = random.randint(1,100)
count = 0
while True:
    num = int(input("Enter a number between 1 to 100: "))
    count += 1
    if num > number:
        print("Too high!")
    elif num < number:
        print("Too low!")
    else:
        print(f"Congratulations!,you guessed it in {count} attempts")
        break
