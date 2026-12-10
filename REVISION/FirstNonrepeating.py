def dictionary(arr) :
    dict = {}
    for num in arr :
        if num in dict :
            dict[num] += 1
        else:
            dict[num] = 1
    for key , values in dict.items():
        if values == 1 :
            return key

        
arr = [1,2,3,1,2,3,4]
print (dictionary(arr))