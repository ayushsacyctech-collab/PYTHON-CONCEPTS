def odd(a):
    if (a%2==1):
        return True 
    else:
        return False
    
def nterm(n):
    OddNumber=0
    count=0
    while (n != count):    
        OddNumber += 1
        if(odd(OddNumber)):
           count+=1
    
    return OddNumber, OddNumber + 1
a=int(input("Enter a number:"))
Odd, Even = nterm(a) 
print(Odd, Even)