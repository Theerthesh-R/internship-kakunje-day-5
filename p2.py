my_set = {10, 20, 30, 40}
print(my_set)
print(20 in my_set)
print(len(my_set))

my_set.add(50)
my_set.remove(30)
my_set.discard(100)
my_set.pop()

for i in my_set:
    print(i)

my_set.clear()
print(my_set)