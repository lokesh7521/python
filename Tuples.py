#Tuples in python : A built_in data types that lets us creat immutable sequences of values,
# tup=(87,64,33,95,76)  // tup[0],tup[1].....
#tup[0]=43 // not allowed in python

#note : tuple is inmutable.
"""
#example
tup=()
print(type(tup))
print(tup)


#example
tup=(1)
print(type(tup))
print(tup)


#exaple
tup=(1.3)
print(type(tup))
print(tup)

#exampe
tup=("lokesh")
print(type(tup))
print(tup)


#example
tup=(1,)
print(type(tup))
print(tup)

"""

#Tuple Methods
 #1. tup.index(el)
#example
tup=(2,1,1,1,1,1,3,1)
print(tup.index(2))   # is mai element ko pta krne ke liye use krte hai ki ye  element konsi index pr h
print(tup.index(3)) 


#2. tup.count(el): counts total occurrenes 

#example
tup=(2,1,1,3,2,1,1,1,3,1)
print(tup.count(1))  
print(tup.count(3)) 
