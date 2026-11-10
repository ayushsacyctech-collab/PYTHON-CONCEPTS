def evenarray(arr):
    n=len(arr)
    res = []
    for i in range (n):
        if (arr[i]%2 == 0):
            res.append(arr[i])
    return res

num=int(input("Enter length of array: "))
arr=[]
n=0
for i in range (num ):
    ans=int(input("Enter number of array : "))
    arr.append(ans)
print (evenarray(arr))