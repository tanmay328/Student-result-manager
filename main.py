student = {}

while True:
    print("\n----student manager----")
    print("1.add student")
    print("2. view student")
    print("3. check result")
    print("4. exit")

    choice = input("enter choice:")

    if choice == "1":
        name = input("enter name of the student: ")
        marks = int(input("enter marks: "))
        student[name] = marks
        print("{name} added")

    elif choice == "2":
        if not student:
            print("no student added")

        else:
            for name,marks in student.items():
                print (name, ":" ,marks)

    elif choice == "3":
        name = input("enter name of the student: ")

        if name in student:
            marks = student[name]

            if marks >= 40:
                print("pass")
            else:
                print("fail")
        else:
            print("not found")

    elif choice == "4":
        print ("exited")
        break

    else:
        print ("invali input")