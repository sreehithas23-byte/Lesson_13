def cube (number):
    return number*number*number

def by_three (number):
    if number % 3 == 0:
        return cube(number)
    else:
        return "If u have brain then enter an multiple of 3 or please don't disturb me okay 😡"

print(by_three(9))
print(by_three(4))