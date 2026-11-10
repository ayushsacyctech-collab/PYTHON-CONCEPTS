def CHECKpassword(password):
    if len(password) < 8:
        return False
    
    cap=False
    run=False
    special=False
    num=False
    for i in password:
        if i.islower():
            run=True
        elif i.isupper():
            cap=True
        elif i.isdigit():
            num=True
        else:
            print(i)
            special=True
    if (cap==True and run==True and num==True and special==True):
        return True
    else:
        return False
 
password=input("PASSWORD: ")

if CHECKpassword(password):
    print ("password VERIFY")
else:
    print ("password not verify")