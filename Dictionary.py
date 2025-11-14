#Dictionary : Dictionary are used to store data values in key:value pairs.  They are unordered,mutable(changeable)& don't allow dusplication keys.
#example

Dict={
    "name":"Lokesh",
    "cgpa":6.9,
    "marks":[98,97,95],
}
print(Dict)


#exampl
info={
    "name":"Lokesh",
    "subjects":["python","java","c++"],
    "cgpa":6.9,
    "marks":[98,97,95],
}
info["name"]="Suresh"
info["Age"]=21
print(info)




#MT Dictionary
#example
null_dict={}
print(null_dict)
print(type(null_dict))


null_dict={}
null_dict["name"]="lokesh"
print(null_dict)



#Nested Dictionary:
#example
Student={
    "name":"Lokesh Kumawat",
    "subjects":{
        "phy":97,
        "math":95,
        "java":91
    }
}

print(Student)
print(Student["subjects"])
Student["subjects"]["math"]             #print(Student["subjects"]["math"])
print(Student["subjects"])



#Dictionary Methods:
#1. MyDict.key()  //returns all keys
#example

Student={
    "name":"Lokesh Kumawat",
    "subjects":{
        "phy":97,
        "math":95,
        "java":91
    }
}
print(Student.keys())
print(list(Student.keys()))



#2. MyDict.values()   // returns all vallues
Student={
    "name":"Lokesh Kumawat",
    "subjects":{
        "phy":97,
        "math":95,
        "java":91
    }
}
print(Student.values())
print(list(Student.values()))



#3. MyDict.items()  // returns all (key,val) pairs as types
Student={
    "name":"Lokesh Kumawat",
    "subjects":{
        "phy":97,
        "math":95,
        "java":91
    }
}
print(Student.items())
print(list(Student.items()))


#4. MyDict.get("key")   // returns the key according to value
Student={
    "name":"Lokesh Kumawat",
    "subjects":{
        "phy":97,
        "math":95,
        "java":91
    }
}
print(Student["name"])
print(Student.get("name"))


#5. MyDict.update(new Dict)  // insert the spacifid items to the dictionary
Student={
    "name":"Lokesh Kumawat",
    "subjects":{
        "phy":97,
        "math":95,
        "java":91
    }
}
Student.update({"city":"delhi"})
print(Student)