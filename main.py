#Write a program to perform the following operations on a List: 
# 1. Create an empty list 
# 2. A list with elements 
# 3. Use * operator 4. Reverse a list

mylist = []
enter = input("Enter an imput: ")
mylist.append(enter)

print(mylist)
a = [1,2,3]*3

print(a)

a.reverse()
print(a)