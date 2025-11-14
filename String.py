#string : string is a data type that stor a sequence of characters.
        # string are defind as "" , '' , ''' '''' 
#example
"""
name1="lokesh kumawat"
name2='suresh kumawat'
name3='''dev kumawat'''
print(type(name1))
print(name1)
print(name2)
print(name3)
""" 
 
 
# use of \n tage: there are use for next line 
#example
"""
name="lokesh kumawat.\ndev kumawat"
print(name)
"""

#use of \t tag: there are use for space 
#example
"""
name="lokesh kumawat.\tdev kumawat"
print(name)
"""

#Basic Operation:
# Concatention : use for add 2 and more the strings
#example
"""
str1="lokesh"
str2="kumar"
str3="kumawat"
str=str1+str2+str3
print(str)
"""

# length of string : there are use for get length of string
#example
"""
name="lokesh"
print(len(name))      #or    str=len(name)
                      #      print(str)
"""



# Indexing:there are use for do indexing of string
#example
"""
name="lokesh"
ch=name[4]         #output:  s
print(ch)
"""
# slicing: accessing part of a string 
#syntax: str[starting_idx: enfing_idx]       // ending idx is not included.
"""                                     
str="LOKESH"
print(str[0:4])
print(str[0:len(str)])
print(str[:4])
"""


# only in python , we are count back side
"""
str="LOKESH"
print(str[-5:-1])      #output:  OKES
"""


#string function

#str.endswith("er")    //serturn true if string ends with substr.
#example
"""
str="i am lokesh kumawat"
print(str.endswith("sh"))
print(str.endswith("at"))
"""

#str.capitalize()  : It is used for capital of 1st letter in string 
#example
"""
str="i am lokesh kumawat"
print(str.capitalize())
"""

#str.replace(old,new): it is used for replac old value to new value.
#example
"""
str="i am lokesh kumawat"
print(str.replace("lokesh","suresh"))
"""


#str.find(word) : return 1st index of 1st occurrer
#example
str="i am studying python from AppnaCollege"
print(str.find("o"))


#str.count("from")    // counrt studing occurrence of substring
#example
str= "I am from studing python from appnacollege"
print(str.count("from"))

