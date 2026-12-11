s = {
    "name":"anu",
    "Dept":"ECE",
    "marks":90
    }

print(s.get("name"))
print(s.keys())
print(s.values())
print(s.pop("Dept"))
print(s)

s.update({"marks":94,"Age":21})
print(s)

d = {}
r = d.setdefault(
    "Dept","CSE"
    )
print(r)
print(d)

a = {
    100:{
        "name":"Arun",
        "Dept":"ECE",
        },
    101:{
        "name":"bal",
        "Dept":"Eee"
        }
    }
print(a[101]["name"])
