########################################################
# def hello_world():
#     print("Hello world!")

# hello_world()
########################################################
# def todays_mood():
#     mood = "😎"
#     print("Today's mood: " + mood)

# todays_mood()
########################################################
# def print_menu(menu):
#     print("Lunch today is: " + menu)

# print_menu("pizza")
########################################################
# def sum(a, b):
#     return a + b

# first = sum(13,27)
# doubled = sum(first,first)
########################################################
# def product(a,b):
#     return a*b

# print(product(22,7))
########################################################
# def classify_age(age):
#     if age < 18:
#         print("Child")
#     else:
#         print("Adult")

# classify_age(20)
########################################################
# def what_time_is_it(hour):
#     if hour == 2:
#         print("taco time")
#     elif(hour == 12):
#         print("pb&j time")
#     else:
#         print("sleep time")
    

# time = what_time_is_it(2)
# print(time)
# time = what_time_is_it(7)
# print(time)
# time = what_time_is_it(12)
# print(time)
########################################################
# def blackjack(score):
#     if score == 21:
#         print("blackjack!")
#     elif score > 21:
#         print("Bust")
#     elif score >= 17 and score < 21:
#         print("Nice hand")
#     elif score < 17:
#         print("hit me")
# blackjack(21)
# blackjack(24)
# blackjack(19)
# blackjack(10)
########################################################
# def get_first(lst):
#     if not lst:
#         print("List is empty")
#     else:
#         index = lst[0]
#         print(index)

# get_first([])
########################################################
# def getLast(lst):
#     if not lst:
#         print("Empty")
#     else:
#         print(lst[-1])

# getLast([3,1,6,7,5])
########################################################
# def counter(stop):
#     for i in range(1,stop+1 ):
#         print(i)
# counter(5)
########################################################
# def sum_ten():
#     for i in range(1,11):
#         print(i)
# sum_ten()
########################################################
# def sum_positive_range(stop):
#     for i in range(1, stop + 1):
#         print(i)

# sum_positive_range(4)
########################################################
# def sum_range(start, stop):
#     for i in range(start,stop+1):
#         print(i)
# sum_range(4,8)
########################################################
def print_negatives(lst):
    for i in lst:
        if i < 0:
            print(i)
print_negatives([3,-2,2,1,-5])
########################################################


