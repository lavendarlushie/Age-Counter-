try:
    age = int(input("Enter your age: "))

    if age <= 0 or age >= 120:
        print("Error: Age not correct!")
    else:
        print("Valid age:", age)
        if age % 2 == 0:
            print("The age is Even.")
        else:
            print("The age is Odd.")

except:
    print("Error: Please enter numbers only.")

else:
    print("No Exception program worked fine.")

finally:
    print("This block will always run (End of Program).")
