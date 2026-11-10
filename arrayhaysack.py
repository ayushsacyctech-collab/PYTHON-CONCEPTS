def hayspack(arr, hay):
    n=len(arr)
    res=[]
    for i in range (n):
        if (arr[i]==hay):
            res.append(i)
        
    return res
num=int(input("Enter length of array: "))
arr=[]
hay=int(input("Enter a number of hay :"))
n=0
for i in range (num ):
    ans=int(input("Enter a number of array : "))
    arr.append(ans)
print (hayspack(arr, hay))