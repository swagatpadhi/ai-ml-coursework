
# List syntax
a = [10, 20, 30, 40, 50]
cricketers = ["Virat", "ABD", "Gayle", "Raina", "Watson"]
fruits_list = ["apple", "guava", "mango"]

#List Slicing
# print(cricketers[0:3:2])

#List Traversing
#1st way
# for i in range(len(cricketers)):
#     print(cricketers[i])
# #2nd way (through values, not indices)
# for i in fruits_list:
#     print(i)

#List Methods
# help(list)

# nums = [3, 1, 2]

# # Add
# nums.append(4)          # [3, 1, 2, 4]
# nums.insert(1, 9)       # [3, 9, 1, 2, 4]
# nums.extend([2, 5])     # [3, 9, 1, 2, 4, 2, 5]

# # Remove
# nums.remove(2)          # first 2 by value: [3, 9, 1, 4, 2, 5]
# x = nums.pop(1)         # by index: x = 9, [3, 1, 4, 2, 5]
# y = nums.pop()          # last item: y = 5, [3, 1, 4, 2]

# # Search
# nums.index(4)           # 2
# nums.count(2)           # 1

# # Order
# nums.sort()             # [1, 2, 3, 4]
# nums.reverse()          # [4, 3, 2, 1]

# # Copy and empty
# b = nums.copy()         # separate list: [4, 3, 2, 1]
# nums.clear()            # nums = [], b is unchanged



