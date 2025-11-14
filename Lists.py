#LISTS : A built_in data type that stores set of value. it can store element of different type (int,float,string,etc.)

#example
"""
marks=[87,64,33,95,76]
print(marks[3])
print(type(mark)) 
"""

"""
student=["lokesh",85,"delhi"]
student[0]="suresh" #allowed in python
print(student)
print(len())
"""

#list slicing : smilar to string slicing 
#   list_name[starting_idx: ending_idx]
#exanple
"""
marks=[87,64,33,95,76]
print(marks[1:4])   #is [64,33,95]
print(marks[ :4])  #is same as marks[0:4]
print(marks[1: ])   # is same as marks[1:len(marks)]
print(marks[-3-1])
"""

#  List Methods
list=[2,1,3]
# 1. list.append(4)  #adds one element at the end == [2,1,3,4]
#example
list=[2,1,3]
list.append(4)
print(list)

#2. list.sort() //short in ascending order [2,1,3]
#example
ist=[2,1,3]
list.sort()
print(list)

#3. list.sort(reverse=True)  // sorts in descending order[3,2,1]
#example
ist=[2,1,3]
list.sort(reverse=True)
print(list)


#4. list.reverse()  //reverse list[3,1,2]
#example
list=[3,1,2]
list.reverse()
print(list)


#5. list.insert(idx,el)  // insert element at index
#example
list=[2,1,3]
list.insert(1,5)
print(list)


# list.remove(1)  // remove first occurence of element [2,3,1]
#example
list=[2,1,3]
list.remove(2)     
print(list)             #output: [1,3]


#6. list.pop(idx)  // removes element at idx 
#example

List=[2,1,3]
List.pop(2)
print(List)





