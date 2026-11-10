def prime(a):
    d=0
    count=0
    while (d<=a):
        d+=1
        if (a%d==0):
            count+=1
    if (count==2):
        return True
    else:
        return False
    
def nTerm(n):
    number=0
    count=0
    while (count!=n):
        number+=1
        if (prime(number)):
            count+=1        
    return number 
a=int(input ("Enetr a number:"))
print (nTerm(a))