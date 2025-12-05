#CALCULATOR

# step1- create function
# step2- take input from user
# step3-print the result

def add( num1, num2,): #function to add two numbers
    return num1 + num2 
    
def subtract( num1, num2,): #function to subtract two numbers
    return num1 - num2

def multiply( num1, num2,): #function to multiply two numbers
    return num1 * num2

def divide( num1, num2,): #function to divide two numbers
    return num1 / num2

def avg( num1, num2,): #function to average two numbers
    return (num1 + num2) / 2

print("Select operation.") 
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")
print("5.Average")

choice = input("Enter choice(1/2/3/4/5): ") 

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

if choice == '1':
    print(num1,"+",num2,"=", add(num1,num2))
elif choice == '2':
    print(num1,"-",num2,"=", subtract(num1,num2))
elif choice == '3':
    print(num1,"*",num2,"=", multiply(num1,num2))
elif choice == '4':
    print(num1,"/",num2,"=", divide(num1,num2))
elif choice == '5':
    print("Average of",num1,"and",num2,"=", avg(num1,num2))
else:
    print("Invalid input")

          
