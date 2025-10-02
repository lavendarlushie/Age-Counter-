def cm_to_m(cm): return cm/100
def m_to_cm(m): return m*100

while True:
    print("\n1. cm → m\n2. m → cm\n3. Exit")
    choice = input("Enter choice: ")
    try:
        if choice == "1":
            cm = float(input("Enter cm: "))
            print("Meters:", cm_to_m(cm))
        elif choice == "2":
            m = float(input("Enter meters: "))
            print("Centimeters:", m_to_cm(m))
        elif choice == "3":
            break
        else:
            print("Invalid Choice ")
    except ValueError:
        print("Enter valid number ")
