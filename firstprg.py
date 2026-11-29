import random

n=random.randint(1,100)
tries=0

while 1:
    guess=int(input("enter ur number:"))
    tries+=1
    if guess<n:
        print("value is less than the number")
    elif guess>n:
        print("value is greater than the number")
    else:
        print(f"you guessed the number in {tries} tries")
        break    
