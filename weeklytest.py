#test QUESTION 1
#def prime(a):
#     count=0
#     i=0
#     while (i!=a):
#        i+=1
#        if (a % i == 0):
#            count += 1
#     if (count==2):
#          return True
#     else:
#           return False
#def nterm(b):
#     counter=0
#     number=0
#     while (counter != b):
#          number += 1
#          if (prime(number)):
#                counter += 1
#     return number
#a=int(input("Enter a number:"))
#print(nterm(a))

#test Question 2

def CHECKconsonentANDvowel(a):
    vowel=0
    consonent=0
    for i in a:
        if i.lower() not in ("aeiou"):
            consonent  += 1 
        else:
            vowel += 1 
    return vowel , consonent 
a=input("Enter a number:")
vowel,consonent=CHECKconsonentANDvowel(a)
print ("vowel:",vowel,"consonent:",consonent)