print("Hello i am  Ai Bot, Whats Your Name?")
Name = input("Enter Your Name: ")
print(f"Nice to meet you, {Name}")

print("How are you feeling today? (good/bad)")
mood = input().lower()

if mood == "good" :
    print("I am Glad to Hear That")
elif mood == "bad":
    print("I am so sad to hear that")
else:
    print("I understand sometimes its hard to express your feelings in wordsB")