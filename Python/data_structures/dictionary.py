
# d = {}
# print(d)
# print(type(d))

# d = {1:"monday", "day":True, False: {1:3}, 3:[2, 4, 6], 7:3}
# print(d)

d = {10:100, 20:200, 30:300, 40:400, 50:500}
# #read
# print(d[20])
# print(d[50])
# #update
# d[20] = 250 
# #create
# d[70] = 700
# print(d)
# #delete
# del d[30]
# print(d)

#iterating through a dictionary

#iterating over keys
# for i in d:
#     print(i)

#iterating over values
# for i in d:
#     print(d[i])
# or
# for i in d.values():
#     print(i)

#dictionary methods

#dictionary questions

d1 = {10:100, 20:200, 30:300, 50: 35}
# print(f"d1 -> {d1}")
d2 = {40:400, 50:500, 60:600}

#merge 2 dictionaries
# d1.update(d2)
# print(d1)

# for i in d2:
#     d1[i] = d2[i]
# print(d1)

#find sum of all values in dictionary

# sum = 0
# for i in d1:
#     sum += d1[i]
# print(f"Total sum of values = {sum}")

# Count frequency of all elements in a list
# l = [1, 1, 1, 2, 2,2, 2,2,2, 3,3, 4, 5,5,5,5, 6,9,9]

# k = d.keys()
# print(k) #result is a view, not a list
# print(type(k))
# key_list = list(k)
# print(key_list)

# d = {}

# for i in l:
#     if i in d:
#         d[i] += 1
#     else:
#         d[i] = 1

# print(f"Frequency of elements -> {d}")

for i in d2:
    if i in d1:
        d1[i] += d2[i]
    else:
        d1[i] = d2[i]

print(d1)