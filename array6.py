def array(arr):
    n=len(arr)
    ans=0
    for i in range (n):
        if (arr[i]>ans):
            ans=arr[i]
    return ans 
num=int(input("Enter length of array:"))
arr=[]
for i in range(num):
    ans=int(input("Enter number of array:"))
    arr.append(ans)
print (array(arr))