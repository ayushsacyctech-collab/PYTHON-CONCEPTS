def array(arr):
    n=len(arr)
    sum=0
    for i in range(n):
        sum += arr[i]

    return sum

num=int(input("Enter length of an Array: "))
arr=[]
sum=0
for i in range (num):
    ans=int(input("enter a number:"))   
    arr.append(ans)
print(array(arr))