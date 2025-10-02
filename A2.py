#Quiz game
score = 0 

print("Q1: What is the capital of India?")
ans = input("Your answer: ")
if ans.lower() == "delhi":
    score += 1

print("Q2: 5 + 7 = ?")
ans = input("Your answer: ")
if ans == "12":
    score += 1

print("Q3: Which is the national animal of India?")
ans = input("Your answer: ")
if ans.lower() == "tiger":
    score += 1

print("Your score:", score, "/ 3")
