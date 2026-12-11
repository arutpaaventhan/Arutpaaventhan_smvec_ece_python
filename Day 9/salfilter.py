n = int(input())
emp = {}
for i in range(n):
    name, sal = input().split()
    emp[name] = int(sal)
th = int(input())

for name in emp:
    if emp[name] > th:
        print(name)
