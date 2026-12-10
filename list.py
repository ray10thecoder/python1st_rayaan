lst = ['apple', 'guava', 'mango', 'banana', 'kiwi']

print("Length of the list:", len(lst))
print("First element of the list:", lst[0])
print("Last element of the list:", lst[-1])

lst.append('Papaya')
print("Updated list:", lst)

lst.remove('guava')
print("Updated list:", lst)

lst.sort()
print("Sorted list:", lst)

lst.pop()
print("Updated list:", lst)

lst.reverse()
print("Reversed list:", lst)

print("multiplication on list:", lst * 2)

lst=lst[:4]
print("Sliced list:", lst)

lst.clear()
print("Updated list:", lst)

