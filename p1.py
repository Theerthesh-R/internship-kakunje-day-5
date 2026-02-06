t1 = (10, 20, "Python", "Code")
t2 = ("A", "B")

print(t1[0])
print(t2[-1])

t1 = tuple(list(t1[:-1]) + ["Program"])
print(t1)

a, b, c, d = t1
print(a, b, c, d)

joined = t1 + t2
print(joined)

print(joined[1:4])
print(t1 * 3)
