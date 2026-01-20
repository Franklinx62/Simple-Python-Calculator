addition =lambda x,y: x + y
subtration=lambda x,y: x - y
multiplication = lambda x,y: x * y
def division(x,y):
    if not y:
        return "you can't devide by zero"
    return x / y
num1 =int(input('enter the number_1:'))
num2 =int(input('enter the number_2:'))
print('addition:',addition(num1,num2))
print('multiplication:',multiplication(num1,num2))
print('division:',division(num1,num2))
print('subtration:',subtration(num1,num2))