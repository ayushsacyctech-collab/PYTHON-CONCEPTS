def dict(arr):
    n=len(arr)
    map = {}
    for i in range(n):
        if arr[i] in map:
            map[arr[i]]+=1
        else:
            map[arr[i]]=1 

    for key, value in map.items():
        if value == 1:
            return key
                   
n=int(input("Enter length of array: "))
arr=[]
greater=0
for i in range (n):
    ans=int(input("enter number of array: "))
    arr.append(ans)
print (dict(arr))