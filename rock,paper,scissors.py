import random

tie=0
user_wins=0
computer_wins=0
rounds=0
options=["rock","paper","scissors"]
play_times=int(input("enter how many times you want to play : "))
while rounds < play_times:
    
    user_input=input("enter rock/paper/scissors or quit : ").lower()
    #if user_input=="quit":
        #break
    if user_input not in options:
        continue
        
    random_number=random.randint(0,2)
    computer_pick=options[random_number]
    print("computer picked",computer_pick)
    rounds+=1
    if user_input=="rock" and computer_pick=="scissors":
        user_wins+=1
    elif user_input=="paper" and computer_pick=="rock":
        user_wins+=1
    elif user_input=="scissors" and computer_pick=="paper":
        user_wins+=1
    elif user_input==computer_pick:
        tie+=1
    else:
        computer_wins+=1
        
print("user wins",user_wins)
print("computer wins",computer_wins)
print( "tie", tie)
print("goodbye")
