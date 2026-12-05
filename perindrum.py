def Pelimdrome(num):
    ans=0
    n=num
    while (n>0):
        reminder=n%10
        ans=ans*10+reminder
        n=n//10
    
    if (num==ans):
        return True
    else:
        return False