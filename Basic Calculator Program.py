#this is a basic calculator program that performs addition, subtraction, multiplication, and division
#the program prompts the user to enter two numbers and an operator, then performs the calculation and displays the result
operator=input("enter an operator (+-*/):")
num1=float(input("enter first number:"))
num2=float(input("enter second number:"))
if operator=='+':
    result=num1+num2
    print("The result is:",result)
elif operator=='-':
    result=num1-num2
    print("The result is:",result)
elif operator=='*':
    result=num1*num2
    print("The result is:",result)
elif operator=='/':
    result=num1/num2
    print("The result is:",result)