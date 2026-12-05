def array(arr,target):
    n=len(arr)
    map=[]
    for i in range(n):
        for j in range (n):
            if (arr[i]+arr[j]==target):
                return [arr[i], arr[j]]

arr = [1,2,3,4,5]
target = 8
print (array(arr,target))