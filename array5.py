def array(arr):
    count=0
    n=len(arr)
    for i in range (n):
        if (arr[i]>10):
            count+=1
    return count
num=int(input("Enter length of array:"))
arr=[]
for i in range(num):
    ans=int(input("Enter number of array:"))
    arr.append(ans)
print (array(arr))