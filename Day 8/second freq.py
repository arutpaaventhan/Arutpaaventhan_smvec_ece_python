a = [4, 4, 2, 2, 2, 3, 3, 5]
freq = {}
for num in a:
    freq[num] = freq.get(num, 0) + 1
first = second = None
for num in a:
    if first is None or freq[num] > freq[first]:
        if num != first:
            second = first
        first = num
    elif num != first:
        if second is None or freq[num] > freq[second]:
            second = num
print(second)
