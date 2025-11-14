'''name = "lokesh"
age = 21
price =5000.00
print(type(name))
print(name)
print(type(age))
print(age)
print(type(price))
print(price)'''



#odd=False
#a=None
#print(type(a))

'''age=23
odd=False
print(type(odd))'''
 
 
''' a=52
 b=65
 sum=a+b
 print(sum)
 print(a+b)'''
 
 
"""a,b=2,3
tex="@"
print(a*tex*b)"""


#name=input("name:")
#rint(name)
 
#age = int(input("age:"))
#print(age)

"""name=input("name :")
age=intlokesh(input("age :"))
print("My name is", name,"and I am", age,"year old")

Food=input("Food:")
Food="yes"if Food=="cake"else "no"
print(Food) 

Food=input("Food:")
print("sweet") if Food=="cake" or Food=="jalebi" else print("not sweet")


age=int(input("age:"))
vote=("no","yes") [age>=18]
print(vote)


a=int(input("a:"))
b=int(input("b:"))
c=a+b
print(c)


a=5
a%=2
print(a)

a=5
a=a+3
print(a)

#not operators 
a=50
b=30
print(not False)
print(not(a>b))

# or operators
a=50
b=30
print((a==b)or(a>b))"""


#type conversion

"""a,b=1,2.0
sum=a+b
print(sum)

a,b=1,"2"
sum=a+b
print(sum)

name1="lk"
name2="sk"
print(name1+name2)"""


#write  a program to input 2 number $ print their sum 

"""first = int(input("enter first number :"))
second = int(input("enter second number:"))
print(first + second)"""


#WAP ato input side of a square & print its area

"""side = float(input("enter square side:"))
print("area=",side*side)"""

#WAP to input 2 floating point number & print their average.


"""a = float(input("enter first:"))
b = float(input("enter second:"))
print("average=",(a+b)/2)"""


#WAP to input 2 int number, a And b. print True if a is greater then or equal to b. if not print False.

"""a=int(input("int number a:"))
b=int(input("int number b:"))
print(a>=b)"""
  
#String

"""str1 = "This is a string. we are creating it in python."
print(str1)


str1 = "This is a string. \t we are creating it in python."
print(str1)"""


#length

"""str1="lokesh"
print(len(str1))
len1=len(str1)
print(len1)
"""

#index
"""str="appna colleg"
ch=str[5]
print(ch)"""


#slicing

"""str="appna college"
print(str[0:4])
print(str[2:len(str)])
print(str[:4])"""

"""str="apple"
print(str[-5:-1])
print(str[-1:-4])"""


#string function.
#str.endswith
"""str="I am studing python from ApnnaCollege"
print(str.endswith("app"))
print(str.endswith("ege"))"""

#str.capitalize()

"""str="i am studying python from appnacollage"
print(str.capitalize())"""


#str.replace(old,new)

"""str="i am studying python from appnacollage"
print(str.replace("python","java"))"""

#str.find(word)

"""str="i am stuying python from appnacollege"
print(str.find("o"))"""

#str.count

"""str="i am from studying python from appnacollege"
print(str.count("from"))
print(str.count("o"))
print(str.count("Q"))"""





#quwsins solve
#WAP to input's first name & print its length.
"""name=input("enter your name:")
print("length of your name is",len(name))
"""

#wap to find the occurrence of '$' in a string.

"""str= "Hi, $Iam the $ symbol $99.99"
print(str.count("$"))"""


#nesting 

"""age= 18
if(age>=18):
    if(age>=80):
        print("can drive")
    else:
        print("cannot drive")
else:
    print("cnnot drive") """
 
 
 #WAP to check if a number entered by the user is odd or even.
"""num= 14
rem=num%2
if(rem==0):
    print("EVEN")
else:
    print("ODD")"""
     
#WAP to find the greaterst of 3 number enered by the user.
"""a=int(input("enter the first number:"))
b=int(input("enter the second number:"))
c=int(input("enter the third number:"))
if(a>=b and a>=c):
    print("first number is largest",a)
elif(b>=a and b>=c):
    print("second number is largest",b)
else:
    print("third is largest",c)"""
    
    
    
#WAP to chek if a number is a multiple of 7 or not.
"""x=int(input("enter number:"))
if(x%5==0):
    print("multiple of 7")
else:
    print("not a multiple")"""
    
# list slicing

"""marks=[87,64,33,95,76]
print(marks[1:4])
print(marks[ :4])
print(marks[1: ])"""

#list methods

#list.append
"""list=[2,1,3]
list.append(4)
print(list)"""

#list.sort
"""list=[2,1,3]
list.sort()
print(list)"""

#
"""list=[2,1,3]
print(list.append(4))
print(list.sort())
print(list)

list=[2,1,3]
(list.append(4))
(list.sort())
print(list)"""


#list.sort(reverse=True)
"""list=[2,1,3]
(list.append(4))
(list.sort(reverse=True))
print(list)

list=["banana","mango","apple","amdrud"]
list.sort()
print(list)

list=["banana","mango","apple","amdrud"]
list.sort(reverse=True)
print(list)"""


#list.reverse
"""list=["a","d","e","f","c"]
list.reverse()
print(list)"""

#list.insert(idx,el)

"""list=[2,1,3]
list.insert(1,5)
print(list)"""

#list.remove
"""list=[2,1,3]
list.remove(0)
print(list)"""

#list.pop(idx)
"""list=[2,1,3]
list.pop(2)
print(list)"""



#tuples in python

"""tup=(2,1,3,1)
print(type(tup))
print(tup[0])
print(tup[1])

tup=()
print(tup)
print(type(tup))

tup=(1)
print(tup)
print(type(tup))

tup=(1.5)
print(tup)
print(type(tup))


tup=("lokesh")
print(tup)
print(type(tup))


tup=("lokesh",1,3,1.5)
print(tup)
print(type(tup))


tup=(1,2,3,4)
print(tup[1:3])
print(type(tup))"""


#tuple methods

#tup.index(el)
"""tup=(2,1,3,1)
print(tup.index(2))"""

#tup.count(el)
"""tup=(2,1,3,1,2,1,4,1,2,2,3,1,1)
print(tup.count(1))
print(tup.count(2))"""




#practic quction

#WAP to ask the user to enter of their 3 favorit movies $ stoe them in a list
"""movies=[]
mov1=input("enter 1st movies:")
mov2=input("enter 2nd movies:")
mov3=input("enter 3rd movies:")

movies.append(mov1)
movies.append(mov2)
movies.append(mov3)
print(movies)

#or  
movies=[]
mov=input("enter 1st movies:")
movies.append(mov)
mov=input("enter 2nd movies:")
movies.append(mov)
mov=input("enter 3rd movies:")
movies.append(mov)
print(movies)

#or

movies=[]
movies.append(input("enter 1st movies:"))
movies.append(input("enter 1st movies:"))
movies.append(input("enter 1st movies:"))
print(movies)"""


#WAP to check if a list contains a palindrime of element.(Hint:use copy()method) [1,2,3,2,1]     [1,"abc","abc",1]

"""list1=[1,2,1]
list2=[1,2,3]

copy_list1=list1.copy()
copy_list1.reverse()
if(copy_list1 == list1):
    print("palindrome")
else:
    print("not palindrome")"""
    
    
    
#WAP  to count the number of students with the "A" grade in the following. ["C","D","A","A","B","B","A"]

"""grade=("C","D","A","A","B","B","A")
print(grade.count("A"))"""

#store the avove values in a list &sort them "A" to "D".  ["C","D","A","A","B","B","A"]
"""
grade=["C","D","A","A","B","B","A"]
grade.sort()
print(grade)
"""

"""collection = set()
collection.add(1)
collection.add(3)
collection.add("hello")
collection.add((1,2,3,4))
collection.add(2)
collection.add(1)
collection.clear()
print(collection)"""


#LOOPS

#WHILE LOOP 

"""i=5
while i>=1:
    print(i)
    i-=1"""

"""i=1
while i<=5:
    print(i)
    i+=1"""
    
#print numbers from 1 to 100.
"""i=1
while i<=100:
    print(i)
    i+=1"""
    
#print number froms 100 to 1.
"""i=100    
while i>=1:
    print(i)
    i-=1"""
    
#print the multiolication table of a number n.
"""= int(input("n:"))
i=1
while i<=10:
    print(n*i)
    i+=1"""
    
#print the element of the following list using a loop:
#[1,4,9,16,25,36,49,64,81,100]

"""num=[1,4,9,16,25,36,49,64,81,100]
indx=0
while indx<len(num):
    print(num[indx])
    indx+=1"""
    
#search for a number x in this tuple using loop:
#(1,4,9,16,25,36,49,64,81,100)
"""num=(1,4,9,16,25,36,49,64,81,100)
x=36
i=0
while i<len(num):
    if(num[i]==x):
        print("FOUND at idx",i)
    i+=1"""
    
    
#FOR LOOP

#print the element of the following list using a loop:
#[1,4,9,16,25,36,49,64,81,100]
""""
nums=[1,4,9,16,25,36,49,64,81,100]
x=49
idx=0
for el in nums:
    if(el==x):
        print("number found at idx",idx)
    idx += 1
        """
        
      
      
      
#function : Block of statements that perform a specific task. 

# def func_name(param1,param2..):    //function definition
    #same worek
# return_name(arg1,arg2..)        //function call
"""
a=10
b=21
sum=a+b               #calc_sum(10,21)
print(sum)

#more lines of code 
a=2
b=10                  #cal_sum(2,10)
sum=a+b
print(sum)

#more lines of code
a=12
b=17                #calc_sum(2,10)
sum=a+b
print(sum)

def calc_sum(a,b):
    sum=a+b
    print(sum)
    return sum
calc_sum(10,21)
calc_sum(2,10)
calc_sum(2,10)

#function definition:
def calc_sum(a,b): #parameters
    return a + b

sum=calc_sum(1,2)   #function call; arguments
print(sum)


def print_hello():
    print("hello")
    
print_hello()


#average of 3 numbers
def calc_avg(a,b,c):
    sum=a+b+c
    avg=sum/3
    print(avg)
    return avg
calc_avg(98,97,95)


# types of function: there are two types
#1. user defind function : in this , we are write salf code
#2. Built-in function   2.user defined function

#1 Built-in function:  print(), len(), type(), range()

print("apnacollege","end=$") #sep(sepretar)=" "

print("lokesh") #end="\n"



def cal_prod(a=1, b=1):
    print(a*b)
    return a*b
cal_prod()


def cal_prod(a, b):
    print(a*b)
    return a*b
cal_prod(1,1)

    
#wap to print the length of a list.(list is the parameter)

cities=["sikar","jaipur","kota","nagor","ajmer"]
def print_len(list):
    print(len(list))
print_len(cities)



#WAP to print the element of a list in a single line. (list os the parameter)
cities=["sikar","jaipur","kota","nagor","ajmer"]
print(cities[0],end="\n")         #output: sikar
print(cities[1],end="\n")         #        jaipur

print(cities[0],end=" ")
print(cities[1],end=" ")       #output: sikar  jaipur


cities=["sikar","jaipur","kota","nagor","ajmer"]
def print_list(list):
    for item in list:
        print(item,end=" ")
print_list(cities)


#WAP to find the factorial of n. (n is the parameter)
n=5
fact=1
for i in range(1,n+1):
    fact *=i
print(fact)


n=5
def cal_fact(n):
    fact=1
    for i in range(1,n+1):
        fact*=i
    print(fact)
cal_fact(5)


#WAP to convert USD to INR.
def converter(usd_val):
    inr_val=usd_val*83
    print(usd_val,"USD=",inr_val,"INR")
converter(73) 



#Recursion: When a function calls itself repeatedly.
# print n to 1 backwords
#recursive function
def show(n):
    if(n==0):
        return
    print(n)
    show(n-1)
show(5)



#returns n!
def fact(n):
    if(n==0 or n==1):
        return 1
    else:
        return n*fact(n-1)
print(fact(6)) 
""" 



"""
#File I/O in python: python can be use to perform operations on a file. (read & write data)
 # Types of all files 
 #1. Text files: txt,docx,.log etc
 #2.Binarty Files: mp4, .mov, .png, . jpeg etc.
 

#Open, read & close File : we have to open a file beforr reading or writing.
f=open("file_name","mode")
#"file_name": sample.txt, demo.docx 
#"mode" : r: read mode, w: write mode
 data =f.read()
 f.close()
 
 
f= open("demo.txt", "r")
data=f.read()
print(data)
print(type(data))
f.close()
"""
"""
# character                      meaning
'r'            open for reading (default)
  'w'            open for writing , truncatung the file first
  'x'            create a new file and open it for writing 
  'a'            open for writing, appending to the end of the file if it File if it File if it exists 
  'b'            binary mode
  't'            text mode (default)
  '+'            open a disk file for updating(reading and writing)
"""
"""
f=open("demo.txt","r")
data=f.read()
print(data)
print(type(data))
f.close()


#Reading a file
data=f.read()  #read entire file 

data=f.readline()   #reads one line at a time 

f=open("demo.txt","r")
data=f.read()
print(data)
f.close()


f=open("demo.txt","r")
line1=f.readline()
print(line1)
f.close
line2=f.readline()
print(line2)
f.close 
"""
"""
#Writing to a file 
f=open("demo.txt","w")
f.write("I want to learn javascropt tomorrow. 123")
f.close()


f=open("demo.txt","a")
f.write("\nThen I'll move to reactJS")
f.close()



f=open("demo.txt","r+")
f.write("abc")
print(f.read())
f.close()
"""
"""
f=open("demo.txt","w+")
#f.write("abc")
print(f.read)
f.close()
 
 
 #with syntex
with open("demo.txt","r") as f:
     data=f.read()
     print(data)
     
     
with open("demo.txt","w") as f:
    f.writ("new data")
  



#Deleting a file : using the os module 
#module (like a code library) is a file written by another programmer that generally has a functions we can use.id
  
import os 
os.remove("simple.txt")
"""

  #Let's Practice 
""" 
#Create a new file "practice.txt"using python.Add the following data in it:
Hi everyone 
we are learning File I/O 
using Java.
I like programming in java.
""" 
""" 
with open("practice.txt","w") as f:
    f.write("Hi everyone\nwe are learning file I/O\n")
    f.write("using java.\nI like programmin in java.")

#WAF that replaces all occurrences of "java" with "python" in avove file.
with open("practice.txt","w") as f:
    f.write("Hi everyone\nwe are learning file I/O\n")
    f.write("using java.\nI like programmin in java.")
with open("practice.txt","r") as f:
    data=f.read()
new_data=data.replace("java","python")
print(new_data)

with open("practice.txt","w") as f:
    f.write(new_data)
 """ 
    
    
#Search if the word "learning" exists in the file or not.
"""
def check_for_word():

    with open("practice.txt","w") as f:
        f.write("Hi everyone\nwe are learning file I/O\n")
        f.write("using java.\nI like programmin in java.")
    with open("practice.txt","r") as f:
        data=f.read()
    new_data=data.replace("java","python")
    print(new_data)

    with open("practice.txt","w") as f:
        f.write(new_data)
    word="learning"
    with open("practice.txt","r") as f:
        data=f.read()
        if(data.find("learning") !=-1):
            print("Found")
        else:
            print("not found")
check_for_word()    
"""

 
"""
#WAF to find in which line of the file does the word "lerning"occur first.
#print-1 if word not found.
def check_for_word():
    word="learning"
    with open("practice.txt","r") as f:
        data=f.read()
        if(data.find("learning") !=-1):
            print("Found")
        else:
            print("not found")
def check_for_line():
    word="learning"
    data=True
    line_no=1
    with open("practice.txt","r") as f:
        while data:
            data=f.readline()
            if(word in data):
                print(line_no)
                return
            line_no+=1
    return -1
check_for_line()
"""

#From a file contatining nimbers separted by comma,print the the count of even numbers.
"""
with open("practice.txt","r") as f:
    data=f.read()
    print(data)
    
    num=""
    for i in range(len(data)):
        if(data[i]==","):
            print(int(num))
            num=""
        else:
            num+=data[i]
            
"""         
       
       
       
       
    
# OOP in Python  :      To map with world scenarios, we started using objects in code.

#This is called object orjiect programming.
#example 
""" 
a=10
b=20
sum=a+b
print(sum)

diff=a-b
print(diff)
"""    
       
"""   
#Class & Object in python:   // class is a blueprint for creating  objects.

#creating class 
class Student:
    name="Lokesh kumawat"
    
#creating object (instance)
s1=Student()
print(s1.name)
"""
""" 
class Car:
    color="blue"         
    brand="mercedes"
    
car1=Car()
print(car1.color)
print(car1.brand)
"""



"""
# init function
#Constructor( init function):    // All classes have a function called_init_(),which is always executed when the class is beung initiated.
#example
class Student:
    name="Lokesh"
    def __init__(self):
        print("adding new student in Database..")

s1=Student() 

#example
class Student:
    def __init__(self,fullname):  #default constructors 
        self.name=fullname
        print("adding new student in Database..")

s1=Student("Lokesh")
print(s1.name)
 
 #example
class Student:
    def __init__(self,fullname):   #parameter constructor
        self.name=fullname
        print("adding new student in Database..")

s1=Student("Lokesh")
print(s1.name)
s2=Student("suresh")
print(s2.name)
"""

"""
# Class & Instance Attributes
#Class.attr
#Obj.attr
 
class Student:
    college_name="appnaCollege"
    def __init__(self,fullname): 
        self.name=fullname
        print("adding new student in Database..")

s1=Student("Lokesh")
print(s1.name)
s2=Student("suresh")
print(s2.name)
print(s1.college_name)
"""
 
 
 
"""
# Methods :  Methods are functions that belong to objects.
#creating class
class Student:
    def __init__(self,fullname):
        self.name=fullname
    def hello(self):
        print("hello",self.name)
 
#cteating object
s1=Student("Lokesh")
s1.hello()



#example
class Student:                         #class
    college_name="appnaCollage"
    
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        
    def welcome(self):
        print("welcome student,",self.name)
        
    def get_marks(self):
        return self.marks
    
s1=Student("Lokesh",95)    #objects 
s1.welcome()
print(s1.get_marks())
"""



"""

# Creat stuent class that takes name $ marks of 3 subjects as arguments in constructor.
#Then create a method to print the average.
class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def get_avg(self):
        sum=0
        for val in self.marks:
            sum+=val
        print("hi",self.name,"your avg score is:",sum/3)
s1=Student("tony stark",[99,98,97])
s1.get_avg()

s1.name="Lokesh"
s1.get_avg()
"""




"""
# Static Methods : Method that don't use the self parameter(work atclass level)
class Student:
    @staticmethod  #decorator
    def college():
        print("ABC College")
    #Decorators allow us to wrap another function in order to extend the behaviour of thewrapped function, without permanently modifying it
class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    @staticmethod
    def hello():
         print("hello")
            
    def get_avg(self):
        sum=0
        for val in self.marks:
            sum+=val
        print("hi",self.name,"your avg score is:",sum/3)
s1=Student("tony stark",[99,98,97])
s1.get_avg()

s1.name="Lokesh"
s1.get_avg()
s1.hello()
"""

#Important :1. Abstraction  2. encapsulation   3.Inheritance   4.Polymorphism

# 1. Abstraction : Hiding the implementation details of a class and only showing the essential features to the user.
"""
class Car:
    def __init__(self):
        self.acc=False
        self.brk=False
        self.clutch=False
    
    def start(self):
        self.clutch=True
        self.acc=True
        print("car started..")
        
car1=Car()
car1.start()
"""



# 2. Encapsulation : Wrapping data and functions into a single unit (object).



#let's practice
#Create Account class with 2 attributes- balance & account no.
# Create methods for debit, credit & printing the balance.
"""
class Account:
    def __init__(self,bal,acc):
        self.balance=bal
        self.account_no=acc
    
    #debit method
    def debit(self,amount):
        self.balance-=amount
        print("Rs.",amount,"was debited")
        print("total balance=",self.get_balance())
    def credit(self,amount):
        self.balance+=amount
        print("Rs.",amount,"was credited")
        print("total balance=",self.get_balance())


    def get_balance(self):
        return self.balance
    
acc1=Account(10000,12345)
acc1.debit(1000)
acc1.credit(500)

print(acc1.balance)
print(acc1.account_no)
"""




#del keyword : Used to delect object properties or object itself.
"""
del s1.name
del s1

#example
class Student:
    def __init__(self,name):
        self.name=name
    
s1=Student("Lokesh")
print(s1.name)
del s1.name
print(s1.name)
"""




# Private(loke) attributes & methods 
#Conceptual Implementations in python :  Private attributes & methods are meant to be used only within the class and are bot accessible from outside the class.
"""
class Account :
    def __init__(self,acc_no,acc_pass):
        self.acc_no=acc_no
        self.acc_pass=acc_pass
        
                                        #public
acc1=Account("12345","abcde")

print(acc1.acc_no)
print(acc1.acc_pass)



class Account :
    def __init__(self,acc_no,acc_pass):
        self.acc_no=acc_no
        self.__acc_pass=acc_pass
        
                                        #private
acc1=Account("12345","abcde")

print(acc1.acc_no)
print(acc1.__acc_pass)
"""


"""
class Account :
    def __init__(self,acc_no,acc_pass):
        self.acc_no=acc_no
        self.acc_pass=acc_pass
    
    def reset_pass(self):
        print(self.__acc_pass)
                                        #public
acc1=Account("12345","abcde")

print(acc1.acc_no)
print(acc1.acc_pass)
"""


#Inheritance : When one class(child/derived) drives the properties & methods of another class(parent/base).
"""
class Car:
    ....
    
    class ToyotaCar(Car):
        ....
"""
"""
#example
class Car:
    @staticmethod
    def start():
        print("Car stsrted.")
        
    @staticmethod
    def stop():
        print("car started.")
        
class ToyotaCar(Car):
    def __init__(self,name):
        self.name=name
        
car1=ToyotaCar("fortuner")
car2=ToyotaCar("prius")

print(car1.name)
print(car1.start()) 


#Inheritance:  types(3) : 1.single inheritance 2.multi-level inheritance 3.multiple Inheritance

#1.single inheritance:
class Car:
    @staticmethod
    def start():
        print("Car stsrted.")
        
    @staticmethod
    def stop():
        print("car started.")
        
class ToyotaCar(Car):
    def __init__(self,name):
        self.name=name
        
car1=ToyotaCar("fortuner")
car2=ToyotaCar("prius")

print(car1.name)
print(car1.start()) 

#multi-level inheritance:
class Car:
    @staticmethod
    def start():
        print("Car stsrted.")
        
    @staticmethod
    def stop():
        print("car started.")
        
class ToyotaCar(Car):
    def __init__(self,brand):
        self.brand=brand
        
class Fortuner(ToyotaCar):
    def __init___(self,type):
        self.type=type
        
car1=Fortuner("diesel")
car1.start()
"""

#multi inheritance:
"""
class A:
    varA="welcome to class A"
class B:
    varB="welcome to class B"
    
class C(A,B):
    varC="welcome to class C"
    
c1=C()

print(c1.varC)
print(c1.varB)
print(c1.varA)
"""




#Super method:  super() method is used to access methods of the class.
"""
class Car:
    def __init__(self,type):
        self.type=type
    @staticmethod
    def start():
        print("Car stsrted.")
        
    @staticmethod
    def stop():
        print("car stopped.")
        
class ToyotaCar(Car):
    def __init__(self,name,type):
        self.name=name
        super().__init__(type)
        super().start()  
car1=ToyotaCar("prius","electric")
print(car1.type)
"""


#class method: A class method is bound to the class & receives the class as an implicit first argument.
#Note- static method can't access or modify class state & generally for utility.
"""
class Student:
    @classmethod    #decorator
    def college(cls):
        pass  
"""  
"""
class Person:
    name="Lokesh"
    def changName(self,name):
        self.name=name
        
p1=Person()
p1.changName("Rahul")
print(p1.name)
print(Person.name)
"""



#Property : We use @property decorator on any method in the class to use the method as a property.
"""
class Student:
    def __init__(self,phy,chem,math):
        self.phy=phy
        self.chem=chem
        self.math=math
   #def calcPercentage(self):
   #    self.percentage=str((self.phy+self.chem+self.math)/3)+"%"
    @property
    def percentage(self):
        return str((self.phy+self.chem+self.math)/3)+"%"
    
stu1=Student(98,97,99)
print(stu1.percentage)

stu1.phy=86
print(stu1.percentage)
"""


# Polymorphism: Operator Overloading
#When the same operator is allowed to have different meaning according to the contect.

#Operators & Dunder functions

#a+v     #addition            a.--add--(b)
#a-b     #subtraction         a.--sub--(b)
#a*b     #multiplication      a.--mul---(b)
#a/b     #division            a.--truediv---(b)
#a%b     #addition            a.--mod---(b)

"""
#example 
print(1+2)   #3
print(type(1))



print("apna"+"college")    #concatenate
print(type("apna"))



print([1,2,3]+[4,5,6])       #merge
print(type([1,2,3]))
"""



#Complex numbers :
class Complex:
    def __init__(self,real,img):
        self.real=real
        self.img=img
        
    def showNumber(self):
        print(self.real,"i+",self.img,"j")
        
        
    def add(self,num2):
        newReal=self.real+num2.real
        newImg=self.img+num2.img
        return Complex(newReal,newImg)
    
    
num1=Complex(1,3)
num1.showNumber()

num2=Complex(4,6)
num2.showNumber()
   
   
num3=num1.add(num2)
num3.showNumber()