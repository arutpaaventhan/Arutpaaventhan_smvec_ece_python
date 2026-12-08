a = input()
b = ['a','A','e','E','i','I','o','O','u','U']
count = 0
cons = 0
for ch in a:
    if ch.isalpha():
        if ch in b:
            count+=1
        else:
            cons+=1
print("Vowels:",count)
print("Consonants:",cons)
