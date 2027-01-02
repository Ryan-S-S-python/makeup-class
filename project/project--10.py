age = int(input("Enter your age:"))
if age >= 10:
    if age <= 20:
        print("You can enroll in the class.")
    else:
        print("You cannot enroll in the class.You are older than 20.")
else:
    print("You cannot enroll in the class.You are younger than 10.")