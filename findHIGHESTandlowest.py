def highestandsmallest(a):
    highest=0
    smallest=9999
    while (a>0):
        temp=a%10
        a=a//10
        if (temp>highest):
            highest=temp

        if(temp < smallest):
            smallest=temp
    return highest - smallest 
a=int(input("Enter a number: "))
print (highestandsmallest(a))