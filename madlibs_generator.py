'''
name = input("Enter your name: ")
place = input("Enter a place: ")
animal = input("Enter an animal: ")
adjective = input("Enter an adjective: ")
food = input("Enter a food: ")
verb = input("Enter an action word: ")
superpower = input("Enter a superpower: ")

story = f"""
One morning, {name} woke up and decided to visit {place}.
On the way, a {adjective} {animal} appeared.

The animal offered {name} some magical {food}.
After eating it, {name} suddenly gained the power of {superpower}.

Everyone was shocked when {name} started to {verb}.
From that day onwards, {name} became a famous superhero!
"""

print("\n--- Your Adventure Story ---")
print(story)
'''
with open("story.txt","r") as f:
    story=f.read()

words=set()
start_of_word= -1

target_start="<"
target_end=">"

for i,char in enumerate(story):
    if char==target_start:
        start_of_word=i
    if char==target_end and start_of_word != -1:
        word=story[start_of_word:i+1]
        words.add(word)
        start_of_word=-1
answers={}
for word in words:
    answer=input("enter a word for "+word+":")
    answers[word]=answer
for word in words:
    story=story.replace(word,answers[word])
print(story)
