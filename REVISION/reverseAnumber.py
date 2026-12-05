def reverse(arr):
    r=len(arr)
    i=0
    res=[]
    while (i<r):
        r-=1
        arr[i],arr[r]=arr[r],arr[i]
        i+=1
        
        
    return arr
        
arr=[1,2,3,4,59]
print (reverse(arr))