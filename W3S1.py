
################################################################
def count_mississippi(limit):
	
    for num in range(1, limit):
	    print( f"{num} mississippi")
    
count_mississippi(6)
################################################################
def swap_ends(my_str):
    if len(my_str) < 2:
        return my_str
    return my_str[-1] + my_str[1:-1] + my_str[0]
print(swap_ends("do")) 
################################################################
# def is_pangram(my_str):
#     alpha = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
#     for i in my_str.lower():
#         if not i in my_str:
#             return False
#         return True
# my_str = "The quick brown fox jumps over the lazy dog"
# print(is_pangram(my_str))

# str2 = "The dog jumped"
# print(is_pangram(str2))
################################################################
# def reverse_string(my_str):
#    reverse = my_str[::-1]
#    return reverse
# my_str = "live"
# print(reverse_string(my_str))
################################################################
# def first_unique_char(my_str):
#     for i, ch in enumerate(my_str):
#         if my_str.count(ch) ==1:
#             return i
#     return -1

# my_str = "leetcode"
# print(first_unique_char(my_str))

# str2 = "loveleetcode"
# print(first_unique_char(str2))

# str3 = "aabb"
# print(first_unique_char(str3))
################################################################
def min_distance(words, word1, word2):
    last_pos = -1       
    min_dist = float('inf')  
    for i, ch in enumerate(words):
        if ch == word1 or ch == word2:
            if last_pos != -1 and words[last_pos] != ch:
                min_dist = min(min_dist, i - last_pos)
            last_pos = i   

    return min_dist

        
################################################################
################################################################
