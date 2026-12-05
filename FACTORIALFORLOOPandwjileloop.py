def factorial(fact):
    multi=1
    for i in range (1,fact+1):
        multi=i*multi
    return multi
fact=int(input("Enter a number"))
print(factorial(fact))

