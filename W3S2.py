######################################################################
# def sum_of_number_strings(nums):
#     sum = 0 
#     for i in nums:
#         sum += int(i)
#     return sum

# nums = ["10", "20", "30"]
# sum = sum_of_number_strings(nums)
# print(sum)
######################################################################
# def remove_duplicates(nums):
#     no_dups = set(nums)
#     return no_dups

# nums1 = [1,1,1,2,3,4,4,5,6,6]
# print(remove_duplicates(nums1))
######################################################################
# def reverse_only_letters(s):
#     letters = ""
#     for c in s:
#         if c.isalpha():
#             letters = c + letters
#     result = ""
#     index = 0
#     for c in s:
#         if c.isalpha():
#             result += letters[index]
#             index += 1
#         else:
#             result += c
#     return result


# s = "a-bC-dEf-ghIj"
# print(reverse_only_letters(s))
######################################################################
# def longest_uniform_substring(s):
#     if s == "":
#         return 0

#     longest = 1
#     current = 1

#     for i in range(1, len(s)):
#         if s[i] == s[i - 1]:
#             current = current + 1
#             if current > longest:
#                 longest = current
#         else:
#             current = 1

#     return longest


# s1 = "aabbbbCdAA"
# print(longest_uniform_substring(s1))  # 4

# s2 = "abcdef"
# print(longest_uniform_substring(s2))  # 1
######################################################################
# def find_poisoned_duration(time_series, duration):
#     if not time_series:
#         return 0

#     total = 0

#     for i in range(len(time_series) - 1):
#         gap = time_series[i + 1] - time_series[i]
#         if gap < duration:
#             total += gap
#         else:
#             total += duration

#     total += duration
#     return total


# # Example usage
# time_series = [1, 4, 9]
# damage = find_poisoned_duration(time_series, 3)
# print(damage)  # 8
######################################################################
def sum_of_unique_elements(lst1, lst2):
    lst2_set = set(lst2)
    
    count_dict = {}
    for element in lst1:
        count_dict[element] = count_dict.get(element, 0) + 1
    
    unique_sum = 0
    for element, count in count_dict.items():
        if count == 1 and element not in lst2_set:
            unique_sum += element
    
    return unique_sum

lstA = [1, 2, 3, 4]
lstB = [3, 4, 5, 6]
lstC = [7, 7, 7, 7]

sum1 = sum_of_unique_elements(lstA, lstB)
print(sum1)

sum2 = sum_of_unique_elements(lstC, lstB)
print(sum2)
######################################################################