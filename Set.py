#Set: // set""" is the collection of the unordered items . each element in the set must  be unique &immutable.
num={1,2,3,4}
set2={1,2,2,2,}   #repeated elements stored only so it resolved to {1,2}
null_set=set() #empty set syntex
#example 

collection={1,2,3,4,2,"word","hello","world"}
print(collection)
print(type(collection))
#note: set=mutable but set of element is immutable.

#null_set=set()   #empty set syntex
collection=set() #empty set;syntex
print(type(collection))
print(collection)



#Set Methods:
#1. set.add(el)  // add an element
#example
collection=set()
collection.add(1)
collection.add(2)
collection.add(2)
collection.add(3)
print(collection)

#example 
collection=set()
collection.add(1)
collection.add(2)
collection.add("appnacollege")
collection.add((1,2,3,4))
#collection.add([1,2,3,4])       #error
print(collection)



#2. set.remove(el)
collection=set()
collection.add(1)
collection.add(2)
collection.add(2)
collection.add(3)
collection.remove(2)
print(collection)



#3. set.clear()  //empties the set
collection=set()
collection.add(1)
collection.add(2)
collection.add(1)
collection.add(3)                               #output: set()
collection.add("hello")
collection.add((1,2,3,3,4))
collection.clear()
print(collection)




#4. set.pop()    // removes a randem values 
collection={"hello","appnacollege","world","coding","python"}
print(collection.pop())

#example:
collection={"hello","appnacollege","world","coding","python"}
collection.pop()
print(collection)



#5. set.union(set2)  //combines both set values $ return new
#example
set1={1,2,3}
set2={2,4,3}
print(set1.union(set2))
print(set1)
print(set2)



#6. set.intersection(set2):  // combines common value $returns new
set1={1,2,3}
set2={2,4,3}
print(set1.intersection(set2))
print(set1)
print(set2)


