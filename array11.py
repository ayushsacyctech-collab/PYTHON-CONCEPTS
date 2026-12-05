def array(arr):
    r=len(arr)-1

    l=0
    while (l<r):
        arr[l],arr[n]=arr[n],arr[l]
        n=n-1
        l=l+1
    return arr
n=int(input("Enter length of array:"))
arr=[]
for i in range(n):
    ans=int(input("Enter number of array"))
    arr.append(ans)
print (array(arr))