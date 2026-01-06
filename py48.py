# To find the factors of user input

#Goes from 1 to number and checks if the number is divisible by i.If yes, it is a factor
def print_factor(number):
    print("The factors of", number, "are:")
    for i in range(1, number + 1):
        if number % i == 0:
            print(i)
#Taking input form the user
num = int(input("Enter your number find its factors: "))

#Calling the function
print_factor(num)

#Above program for find the factors of a number provided by the user
# can also be written using list comprehension as below


