#This is comment
#print("Hello")

"""Welcome to the python course
with comma in the first line to the last one get commented"""

"""وقتی که میخوای کد بنویسی و تو یه خط جا نمیشه با بک
 اسلش میره خط بعد بعد میتونی که کدتو پشت هم اجرا کنی"""

"""total=1+2+3+\
   4+5+6
print(total)خروجی 21 چاپ میشه"""
"""variable = 10
print(type(variable)) # int
variable = "Chris"
print(type(variable))"""

'''even_numbers = []
for i in range(10):
 if i % 2 == 0:
  even_numbers.append(i)
print(even_numbers)
even_numbers = [num for num in range(10) if num % 2 == 0]
print(even_numbers)'''
'''num1,num2,num3=1,3,5
print(num2)'''
'''
2/2
=1.0
2//2
=1
'''
'''
2>3
=False
2<3
=True
'''
'''
5 is 5
=True
5 is 4
=False
'''
'''fruits = ["apple", "banana", "cherry", "kiwi", "guava"]
last_fruit = fruits.pop()
print(last_fruit)
print(fruits)'''
'''
index_cherry = fruits.index("cherry")
print(index_cherry)

count_banana = fruits.count("banana")
print(count_banana)
fruits.sort()
print(fruits)
fruits.reverse()
print(fruits)
fruits.clear()
print(fruits)

numbers = [1,2,3,4,5,6,7,8,9,10]
for number in numbers:
 print(number)
for index, number in enumerate(numbers):
 print(f"Index {index}: {number}")

squares = [x**2 for x in range(10)]
print(squares)
evens = [i for i in range(10) if i % 2 == 0]
print(evens)'''

#دو روش پایین جفتشون یه جور ان 
'''even_numbers = []
for i in range(10):
 if i % 2 == 0:
  even_numbers.append(i)
print(even_numbers)
even_numbers = [num for num in range(10) if num % 2 == 0]
print(even_numbers)'''
'''
result = [x if x % 2 == 0 else -x for x in range(10)]
print(result)
 # Output: [0, -1, 2, -3, 4, -5, 6, -7, 8, -9]'''

'''
words = ["hello", "world", "Python", "list", "comprehension"]
lengths = [len(word) for word in words]
print(lengths)
# Output: [5, 5, 6, 4, 13]'''