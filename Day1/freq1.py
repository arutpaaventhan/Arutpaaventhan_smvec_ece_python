num = abs(int(input("Enter the number:")))
freq = [0]*10
if num == 0:
    freq[0]=1
while num >0:
    digit = num%10
    freq[digit]+=1
    num //= 10
for digit in range(10):
    if freq[digit]>0:
        print(digit,";",freq[digit])
