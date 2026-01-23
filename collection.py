import collections
# print(collections.__doc__)

fruits = ['apple', 'banana', 'cherry', 'date', 'apple', 'fig', 'grape']

# print(collections.Counter(fruits))
# print(collections.Counter(fruits).most_common(2))
word_dict = collections.defaultdict(list)
word_dict['python'].append('A programming Language')
print(word_dict)