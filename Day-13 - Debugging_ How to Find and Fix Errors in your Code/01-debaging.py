#every one get bugs
#step-1= Describe the problems
##examples
#def my_function():
#    for i in range(1, 20):
#        if i == 20:
#            print("You got it")
#so, to fix this bug you have to be increase the range of the numbers that is 20 to 21 to get the values of the 20.
#my_function()



#step-2= reproduce the Bug
from random import randint
dice_imgs = ["1", "2", "3", "4", "5", "6"]

dice_num = randint(1, 6)
#in this case is the our bug is the range int that we give for it is between 1 and 6 including 1 and 6, in this case we got an error bug becouse of the range that we have the list is only upto 5 index, so when we try to access by using the 6 in index that is that we have got the error and the bug. so you should have to be fix it into 5 and 1 into 0. that is it.
print(dice_imgs[dice_num])
