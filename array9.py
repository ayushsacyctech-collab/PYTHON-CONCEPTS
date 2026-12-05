def array(arr):
    n=len(arr)
    res=[]
    for i in range (n-1,-1,-1):
        res.append(arr[i])
    return res
n=int(input("Enter length of array:"))
arr=[]
for i in range(n):
    ans=int(input("Enter number of array"))
    arr.append(ans)
print (array(arr))