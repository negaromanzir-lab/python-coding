#every one get bugs
#step-1= Describe the problems
##examples
#def my_function():
#    for i in range(1, 20):
#        if i == 20:
#            print("You got it")
#so, to fix this bug you have to be increase the range of the numbers
# that is 20 to 21 to get the values of the 20.
#my_function()



#step-2= reproduce the Bug
#from random import randint
#dice_imgs = ["1", "2", "3", "4", "5", "6"]
#dice_num = randint(1, 6)
#in this case is the bug is the range int that we give for it is
# between 1 and 6 including 1 and 6, in this case we got an error
# bug because of the range that we have the list is only up to 5
# index, so when we try to access by using the 6 in index that is
# that we have got the error and the bug. so you should have to be
# fixed it into 5 and 1 into 0. that is it.
#print(dice_image[dice_num])


# #Step-3= Play Computer 
#year =int(input("What is your year of birth? "))
#if year > 1980 and year <= 1994:
#    print("You are a millennia.")
#elif year > 1994:
#    print("You are a Gen Z.")
#in this case the bug is when we try to input the 1994 as input
# nothing is display so in that case we have a bug. and to fix
# this bug you can fix this line of code like this and now the
# bug is fixed. year <= 1994:


#Step-4= Fix the Errors 
#age = int(input("How old are you? "))
#if age >= 18:
#    print(f"You can drive at age {age}.")
#in this code the above we have the error which is the first
# one is the age it should be int data type, so you have to be
# fixed it ti be input the user into integers and in the
# print function to be print  the variable with the string
# you have to be added the f* at outside the double count.

#Step-5= Print is your friend.
#pages = 0
#word_per_page = 0
#pages = int(input("Number of pages: "))
#word_per_page = int(input("Number of words per page: "))
#total_words = pages * word_per_page
#print(total_words)

#step-6 = Use a Debugger.
new_item = []


def mutate(a_list):
    global new_item
    b_list = []
    for item in a_list:
        new_item = item * 2
    b_list.append(new_item)
    print(b_list)

mutate([1, 2, 3, 4, 5, 8, 13])
#In this bug we have to get the final result like this [2, 4, 6, 8, 10, 16, 26].
# so fix this bug. you have to simply like this by using the click the
# tap and add the indentation into this line of code. b_list.append(new_item)


#Tips of digging
#7-Take a break.
#8-Ask a Friend.
#9-Run Often.
#10-Ask StackOverFlow.