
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

#mutability in list
# l = [23, 59, 92, 25, 985]
# print(l[0])
# l[0] = 75
# print(l[0])


#List Questions

num_list = [-10, 2, 39, -78, 50, 49, -60]
# num_list = [10, 20, 50, 79, 90]

# for i in range(0,len(num_list),1):
#     if num_list[i] < 0:
#         print(f"{num_list[i]} is -ve")
#     else:
#         print(f"{num_list[i]} is +ve")

# sum = 0
# for val in num_list:
#     sum += val

# print(f"Mean of {num_list} is = {sum/len(num_list)}")

# greatestVal = num_list[0]
# for i in range(1, len(num_list), 1):
#     if num_list[i] > greatestVal:
#         greatestVal = num_list[i]

# print(f"Greatest Value = {greatestVal} @ index {num_list.index(greatestVal)}")

# largest = num_list[0]
# secondLargest = num_list[0]

# for i in range(1, len(num_list)):
#     if num_list[i] > largest:
#         secondLargest = largest
#         largest = num_list[i]
#     elif num_list[i] > secondLargest and num_list[i] != largest:
#         secondLargest = num_list[i]

# print(largest)
# print(secondLargest)


#list sorted or not

# for i in range(len(num_list)-1):
#     if num_list[i] > num_list[i+1]:
#         print("List not sorted")
#         break

# else:
#     print("List is sorted")
    














