## simple calculator (real)
userinput = input('Evening, Enter calculation: ')
a, op, c = userinput.split()
def calculation(a, op, c):
    a = float(a)
    c = float(c)
    if op == '+':
        return a + c
    elif op == '-':
        return a - c
    elif op == '*':
        return a * c
    elif op == '/':
        if c == 0:
            return 'Error: Division by zero'
        else:
            return a / c
result = calculation(a, op, c)
print("Result; ", result)
while False:
    print("Wrong input!!")
    userinput = input('Evening, Enter calculation: ')
    a, op, c = userinput.split()
    result = calculation(a, op, c)
    print('Result:', result)