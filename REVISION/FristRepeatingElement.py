def dictionary(arr) :
    dict = {}
    for num in arr :
        if num in dict :
            return num
        else:
            dict[num] = 1
        
arr = [1,2,3,4,4,2,3,2]
print (dictionary(arr))