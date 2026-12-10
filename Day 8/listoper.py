a = [1,2,3]
''' add element at last'''
a.append(4)
print(a)
''' add element using index value'''
a.insert(4,5)
print(a)
''' add the max element with one command'''
a.extend([6,7,8])
print(a)
''' remove the specific number'''
a.remove(8)
print(a)
'''remove the number using index value'''
a.pop(5)
print(a)
'''remove all element in a list'''
a.clear()
print(a)

b = [5,2,7,1,9]
'''print the value in asc order inside sort fun (reverse =True) print des order'''
b.sort(reverse =True)
print(b)
'''rev the total element in list'''
b.reverse()
print(b)

c=[5,6,7,8,5]
'''print index val to specific ele'''
print(c.index(6))
'''count the same  ele in list'''
print(c.count(5))

for value in set(c):
    print(value,c.count(value))
