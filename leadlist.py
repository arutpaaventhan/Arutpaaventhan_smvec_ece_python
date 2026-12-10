a = [16, 17, 4, 3, 5, 2]
lead = []
maxi = a[-1]
lead.append(maxi)
for i in range(len(a) - 2, -1, -1):
    if a[i] >= maxi:
        lead.append(a[i])
        maxi = a[i]
lead.reverse()
print(lead)
