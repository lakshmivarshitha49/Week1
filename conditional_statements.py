# Write a program to print largest number using if-elif-else
a=int(input("Enter a value:"))
b=int(input("Enter b value:"))
c=int(input("Enter c value:"))
if a>b & a>c:
    print("a is big")
elif b>c:
    print("b is big")
else:
    print("c is big")
    
# Write a program to print even or odd using if-else
num=int(input("Enter the number:"))
if num%2==0:
    print("The given number is Even")
else:
    print("The given number is odd")

#write a Program to check whether a person is eligible to vote or not using if-else
age = int (input("Enter your age:"))
if age>=18:
    print("You are eligible to vote !!")
else:
    print("Sorry! you have to wait !!")
