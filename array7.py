def array(arr):
    n=len(arr)
    res=[]
    for i in range(n):
        if (arr[i]<2):
            continue

        count = 0
        for j in range(1, arr[i]+1):
            if (arr[i]%j==0):
                count += 1

        if count == 2:
            res.append(arr[i])
    return res
        
   
a=int(input("Enter length of array:"))
arr=[]
for i in range(a):
    ans=int(input("Enter number of array"))
    arr.append(ans)
print (array(arr))