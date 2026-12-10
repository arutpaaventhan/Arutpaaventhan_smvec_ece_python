names = ["Arun", "Bala", "Kumar", "Deepak"]
marks = [85, 95, 85, 70]
students = list(zip(names, marks))
students.sort(key=lambda x: x[1], reverse=True)
for rank, (name, mark) in enumerate(students, start=1):
    print(rank, name, mark)
