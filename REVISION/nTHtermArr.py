def Prime(arr):
    res=[]
    for num in range (len(arr)):
        count=0
        for j in range (1,arr[num]+1):
            if arr[num]%j==0:
                count+=1
        if count==2:
            res.append(arr[num])

    return res

arr=[1,2,3,4,5]
print (Prime(arr))