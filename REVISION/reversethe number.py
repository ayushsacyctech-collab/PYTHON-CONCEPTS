def reverse(arr):
    n=len(arr)
    r=len(arr)-1
    l=0
    for i in range (n):
        num=arr[i]
        ans=0
        while num > 0:
            temp = num % 10
            ans = ans * 10 + temp
            num = num // 10
        arr[i]=ans

    while (l<r):
        arr[l],arr[r]=arr[r],arr[l]
        l+=1
        r-=1
    return arr

arr=[123,456,789]
print(reverse(arr))