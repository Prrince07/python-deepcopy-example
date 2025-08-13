import copy
original = {'name': 'Prince', 'marks': {'math': 90, 'science': 95}}

deep = copy.deepcopy(original)

deep['marks']['math'] = 100

print("Original:", original)
print("Deep Copy:", deep)