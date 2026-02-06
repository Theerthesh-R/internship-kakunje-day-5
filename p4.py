student = {"name": "Anu", "age": 20, "course": "Python"}

print(student.keys())
print(student.values())
print(student.items())

print(student["name"])
print(student.get("course"))

student["marks"] = 85
student["age"] = 21

student.pop("course")
student.popitem()

for k, v in student.items():
    print(k, v)