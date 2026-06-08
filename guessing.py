import random
random_number=random.randint(1,100)
print("Guess the number only b/w 1 to 100")
while True:
    guess=int(input("enter your guessing number:"))
    if guess<random_number:
              print("Too low!Try again")
    elif guess>random_number:
              print("Too high!Try again")
    else:
             print("congratulations! You guessing number is correct")
             break    
