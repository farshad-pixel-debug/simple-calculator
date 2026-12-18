input_ = input("welcome to simple calculator, ")
firstnumber = input_.split()[0]
secondnumber = input_.split()[2]
operation = input_.split()[1]
if operation == "+":
    print(float(firstnumber) + float(secondnumber))
elif operation == "-":
    print(float(firstnumber) - float(secondnumber))
elif operation == "*":
    print(float(firstnumber) * float(secondnumber))
elif operation == "/":
    if secondnumber == "0":
        print("Error: Division by zero is not allowed.")
    else:
        print(float(firstnumber) / float(secondnumber))
exit()