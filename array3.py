def multiarray(arr, m):
    n=len(arr)
    for i in range (n):
        arr[i] *= m
    return arr
num=int(input("Enter length of array: "))
arr=[]
n=0
for i in range (num ):
    ans=int(input("Enter a number of array : "))
    arr.append(ans)
m=int(input("Enter a number to multiply:"))
print (multiarray(arr, m))