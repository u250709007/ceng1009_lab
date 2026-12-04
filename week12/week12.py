# # # # # # def combine(list1, list2):
# # # # # #     combined = list1 + list2
# # # # # #     print(combined)
# # # # # #
# # # # # # a = [1, 23, 4]
# # # # # # b = [564, 456, 3, 2]
# # # # # # combine(a, b)
# # # # # #
# # # # # # def common(list1, list2):
# # # # # #     for element in list1:
# # # # # #         if element in list2:
# # # # # #             print(element)
# # # # # #
# # # # # # a = [1,2,3,4,5]
# # # # # # b = [3,4,5,6,7]
# # # # # #
# # # # # # print(common(a, b))
# # # # #
# # # # # def check(list):
# # # # #     reserved = []
# # # # #     for i in list:
# # # # #         reserved.list.insert(0,i)
# # # # #     if list == reserved:
# # # # #         print("palindrome")
# # # # #     else:
# # # # #         print("not palindrome")
# # # # #
# # # # # a = [1,2,3,2,1]
# # # # # check(a)
# # # #
# # # # def second_largest(lst):
# # # #     largest = max(lst)
# # # #     second = None
# # # #     for number in lst:
# # # #         if number != largest:
# # # #             if second is None or number > second:
# # # #                 second = number
# # # #     return second
# # # #
# # # # a = [10, 8, 3, 8, 10, 2]
# # # # print(second_largest(a))
# # #
# # # # def filter_range(lst):
# # # #     result = []
# # # #     for i in lst:
# # # #         if i >= 10 and i <=50:
# # # #             result.append(i)
# # # #     return result
# # # #
# # # # a = [1,2,3,4,5,15,16,23,45,34,22,26,55,56,60]
# # # # print(filter_range(a))
# # #
# # # def interleaveStrings(s1, s2):
# # #     result = ""
# # #     for i in range(len(s1)):
# # #         result += s1[i] + s2[i]
# # #     return result
# # #
# # # print(interleaveStrings("cat", "dog"))
# #
# # def factorial(n):
# #     sum = 1
# #     for i in range(1,n+1):
# #         sum = sum * i
# #     return sum
# #
# # def isStrong(n):
# #     sum = 0
# #     for i in (str(n)):
# #         sum = sum + factorial(int(i))
# #     return sum == n
# #
# # print(isStrong(145))
# from itertools import count
#
# passed = 0
# failed = 0
# total = 0
# count = 0
#
# score = int(input("Enter score: "))
# while score != -1:
#     if score < 60:
#         failed += 1
#     elif score >= 60:
#         passed += 1
#     total = total + score
#     count = count + 1
#     score = int(input("Enter score: "))
#
# print("Passed: " + str(passed))
# print("Failed: " + str(failed))
#
# if count == 0:
#     print("No score entered")
# else:
#     print("Average: ", total/count)
#
#
# def modify(x, numbers):
#    x += 5
#    numbers[0] = x
#    numbers.append(x * 2)
#    return x
# a = 3
# list1 = [1, 2, 3]
# list2 = list1
# list3 = list1[:]
# b = modify(a, list1)
# list2[1] = a + b
# list3.append(b)
# print(a, b)
# print(list1)
# print(list2)
# print(list3)