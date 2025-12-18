print("This program will help you display all the months you want. Enter 0 if you want to exit ")
while True:
    user = int(input("What is the month do you want to display?      "))
    if user > 0:
        yy= 2025
        mm = user
        import calendar
        print(calendar.month(yy,mm))
    elif user > 12:
        print("Error")
    else:
        print("Program ended")  
        break  
