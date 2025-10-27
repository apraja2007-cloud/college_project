#making calculator in python 
num1=int(input("enter the value of number1="))
num2=int(input("enter the value of number2="))
while True:
    print("press 1 to add ")
    print("press 2 to subtract ")
    print("press 3 to multiply")
    print("press 4 to divide ")
    print("press any other key to exit")
    choice=input("enter your choice")
    try:
        choice=int(choice)
    except Exception as e:
        print (f"exception has occured {e}")
        continue
    match(choice):
        case 1: 
            addition=num1+num2
            print(f"sum of num1: {num1} and num2: {num2}= {addition}")
        case 2: 
            subtraction= num1-num2
            print(f"subtraction of num1: {num1} and num2: {num2}= {subtraction}")
        case 3: 
            multiplication=num1*num2
            print(f"multiplication of num1: {num1} and num2: {num2}= {multiplication}")
        case 4:
            division=num1//num2
            print(f"division of num1: {num1} and num2: {num2}={division}")
        case _:
            print("bye bye bye..........")
            break