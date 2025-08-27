import random 
number = random.randint(1,10)   #computeer will chooses number 
guess = 0 
print("welcome to the number guessing game!")
print("you need to choose any number from 1 to 10 ")
while guess != number :         
    guess =  int(input("choose any number between 1 to 10 : "))   
    if (guess < number):
        print("too low ! try againn")
    elif (guess > number):
        print("too highh ! try aginn ")
    else:
        print("youu winn! you guessed right ")
