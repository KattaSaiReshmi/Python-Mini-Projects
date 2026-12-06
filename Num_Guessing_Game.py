import random

#value=random.randrange(-1,11) we get -1 to 10 values randomly but 11 is excluded

top_of_range = input("Type a number:  ")
if(top_of_range.isdigit()):
#isdigit can convert string num to int num but it reject negitive num but accepts str and throws else condition instead of error
    top_of_range = int(top_of_range)
    if(top_of_range<=0):
        print("please enter number > 0 next time")
        quit()
else:
    print("please enter number next time")
    quit()
random_number=random.randint(0,top_of_range)
print(random_number)

guesses=0
while(True):
    guesses+=1
    try:
        userguess = int(input("Guess the number: "))#try method helps us to take negitive numbers and str instead of throwing error
    except ValueError:
        print("Please enter a valid integer")
        continue
        
    if(userguess==random_number):
        print("you got it!")
        break
    elif(userguess>random_number):
        print("your guess is above random number")
    else:
        print("your guess is below random number")
        
print("you got this in",guesses ,"guesses")
