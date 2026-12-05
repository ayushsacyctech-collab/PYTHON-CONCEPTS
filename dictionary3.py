def dict(arr):
    n=len(arr)
    map = {}
    for i in range(n):
        if arr[i] in map:
            return arr[i]
        else:
            map[arr[i]] = 1
            
n=int(input("Enter length of array: "))
arr=[]
greater=0
for i in range (n):
    ans=int(input("enter number of array: "))
    arr.append(ans)
print (dict(arr))