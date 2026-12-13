#slice is used to get a part of the list or string. It is used to get a range of items from a list or characters from a string. The syntax for slicing is as follows:
# list[start:stop:step]

'''
piano_key = ["a", "b", "c", "d", "e", "f", "g"]
print(piano_key[0:3])  # Output: ['a', 'b', 'c']
print(piano_key[2:5])  # Output: ['c', 'd', 'e']
print(piano_key[2:])   # Output: ['c', 'd', 'e', 'f', 'g']
print(piano_key[:4])   # Output: ['a', 'b', 'c', 'd']
print(piano_key[2:5:2])  # Output: ['c', 'e']
print(piano_key[::2])  # Output: ['a', 'c', 'e', 'g']
print(piano_key[::-1])  # Output: ['g', 'f', 'e', 'd', 'c', 'b', 'a']
print(piano_key[-3:])  # Output: ['e', 'f', 'g']
'''

piano_tuple = ("do", "re", "mi", "fa", "so", "la", "ti")
print(piano_tuple[0:3])  # Output: ('do', 're', 'mi')
