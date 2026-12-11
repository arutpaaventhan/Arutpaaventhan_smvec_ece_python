n = int(input())
marks = {}
for i in range(n):
    sub,mark = input().split()
    marks[sub] = int(mark)
to = sum(marks.values())
average = to/len(marks)
print("Total Marks:",to)
print("Average:",average)
