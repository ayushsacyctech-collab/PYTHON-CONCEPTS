def fibonacci(a,b,nthTerm):
    res = []
    res.append(a)
    res.append(b)
    for i in range (2,nthTerm):
        temp=a+b
        res.append(temp)
        a=b
        b=temp
    return res

nthTerm=int(input("Enter nthTerm"))
a=0
b=1
print (fibonacci(a,b,nthTerm))
    