
year = int(input("Which year do you want to check?"))

if year % 4 == 0:
    if year % 100 == 0:
        if year % 400 == 0:
            print("Leap Year.")
        else:
            print("Not Leap Year.")
    else:
        print("Leap Year.")
else:
    print("Not Leap Year.")

#In this the above code we have the debbug that is the variable is that we are deal whith it is should be intiger. so you have to be fix it like this. year = int(input("Which year do you want to check?"))
