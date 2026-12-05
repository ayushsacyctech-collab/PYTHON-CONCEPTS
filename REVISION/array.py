def array(arr,target):
    n = len(arr)
    for i in range (n):
        if arr[i] % 2 == 0 :
            continue
        else:
           arr[i] = arr[i]*target
    return arr


arr = [3,7,8,4,12]
target=2
print (array(arr,target))
