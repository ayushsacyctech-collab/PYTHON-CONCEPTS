def array(arr,target):
    n=len(arr)
    res=[]
    for i in range (n):
        for j in range (i + 1, n):
            if (arr[i] + arr[j] == target):
                res.append((i,j))
                
    return res
            
n=int(input("Enter length of array:"))
arr=[]
target=int(input("Enter a number of target:"))
for i in range (n):
    ans=int(input("Enter number of array:"))
    arr.append(ans)
print (array(arr,target))