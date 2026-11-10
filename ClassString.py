def CountVowelAndConsonent(a):
    consonent=0
    vowel = 0
    for c in a:
        if c.lower() not in  ("aeiou"):
            consonent+=1
        else: 
            vowel += 1
    
    return vowel, consonent

c=input("enter a word:")
vowel, consonent = CountVowelAndConsonent(c)
print("Vowel: ", vowel, "Consnent: ", consonent)
