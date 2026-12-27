
#following is a dictionary, not a set
# s = {}
# print(type(s))

# s = {10, 30, 50, 70, "Sunday", 90}
# for i in s:
#     print(i)


#Set Methods
# s.add(4)
# print(s)

#.remove() gives an error if not found
# s.remove(70)
# print(s)

#.discard() doesn't give any error
# s.discard("70")
# print(s)

# popped_element = s.pop()
# print(popped_element)

# s.clear()
# print(s)
# print(type(s))

set1 = {21, 22, 23, 24, 25}
set2 = {24, 25, 53, 54, 55}

#union
# s = set1 | set2
# s = set1.union(set2)

#intersection
# s = set1 & set2
# s = set1.intersection(set2)

#difference
# s = set1 - set2

#symmetric difference
# s = set1 ^ set2

# print(s)

set2 -= set2
print(set2)













