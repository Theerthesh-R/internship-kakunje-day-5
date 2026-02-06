# s=(1,2,3,4)
# s2=(4)
# s3=(3,)
# print(len(s))
# print(type(s))
# print(type(s2))
# print(type(s3))
# print(s[2])
# l=list(s)
# l.insert(1,3)
# l[2]=9
# s=tuple(l)
# print(s)

# t=(1,3,5)
# (a,b,c)=t
# print(type(a))


# t=(1,3,5,6)
# (a,b,c)=t
# print(type(a))

# t=(1,3,5,6)
# (a,b,*c)=t
# print(type(a))
# print(c)


# t=(1,3,5,6)
# (*a,b,c)=t
# print(type(a))
# print(a)


#set


# s1={1,2,3,4,5}
# s2={9,4,6,2,5}

# orr1=s1.union(s2)
# or2=s1 | s2

# print(orr1)
# print(or2)

# ###################################
# and1=s1.intersection(s2)
# and2=s1 & s2

# print(and1)
# print(and2)

# ################################################
# dif1=s1.difference(s2)

# print(dif1)

# ##############################################
# sym=s1.symmetric_difference(s2)

# print(sym)


# xor=s1 ^ s2

# print(xor)
# #####################################################


# # dictiomary

# d={
#     "A":100,
#     100:"A",
#     "Nmae":"theerthesh",
#     "age":21,
#     'sem':8
# }
# print(type(d))
# print(len(d))
# print(d['age'])
# print(d.get('sem'))

# d['age']=200
# print(d)

# d['class']='AIML-B'
# print(d)

# d.update({'age':22})
# print(d)

# d.update({'usn':108})
# print(d)

# d.pop('age')
# print(d)

# del d[100]
# print(d)

# d.popitem()
# print(d)

# d.clear()
# print(d)

# del d 
# print(d)

##########################


#dictionary inside dictionary

myfamily={
    "child1":{"name":"abc",'age':30},
    "child2":{"name":"efg",'age':350},
"child3":{"name":"ij",'age':306}

}

print(myfamily)
print(myfamily["child2"])
print(myfamily["child2"]['name' \
''])
