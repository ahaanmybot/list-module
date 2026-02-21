#empty list
list1=[]
#list with mixed data types
list1=[66,8.0,"this is fun"]
#adding the value to the list
list1.append(67)
print(list1)
list1.insert(1,65)
print(list1)
print(list1.count(67))
list2=[75,84,76,57,20,27]
list2.sort()
print(list2)
list2.reverse()
print(list2)
print(max(list2))
print(min(list2))
print(len(list2))
#remove 
list2.remove(84)
print(list2)
list2.pop()
print(list2)
list2.clear()
print(list2)
