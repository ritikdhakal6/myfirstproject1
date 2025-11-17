# a =int(input("Enter the first number:"))
# b =int(input("Enter the second number:"))
# c =int(input("Enter the third number:"))

# if(a>=b and a>=c):
#    print("the first number is greatest",a)

#    if(b>=c):
#       print("the second number is greatest",b)

#    else:
#       print("the third number is graetest",c)

# Prompt the user to enter the first number and convert it to an integer
num1 = int(input("Enter the first number: "))

# Prompt the user to enter the second number and convert it to an integer
num2 = int(input("Enter the second number: "))

# Prompt the user to enter the third number and convert it to an integer
num3 = int(input("Enter the third number: "))

# Determine the greatest number using if-elif-else statements
if (num1 >= num2) and (num1 >= num3):
    greatest = num1
elif (num2 >= num1) and (num2 >= num3):
    greatest = num2
else:
    greatest = num3

# Print the greatest number
print("The greatest number is:", greatest)