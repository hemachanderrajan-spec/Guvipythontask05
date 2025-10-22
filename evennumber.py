#To check for squares even numbers
numbers = [1,2,3,4,5,6,7,8,9,10]
even_number = lambda x: x % 2 == 0
roots = []

for num in numbers:
    if even_number(num):
        roots.append(num**2)

print(roots)