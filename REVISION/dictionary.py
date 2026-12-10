
def dictionary(arr):
    ans = {}
    for num in arr:
        if num in ans:
            ans[num] += 1
        else:
            ans[num] = 1    
    return ans

arr=[1,1,1,2,2,2,3,4,5,6]
print(dictionary(arr))