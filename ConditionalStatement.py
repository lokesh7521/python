#ConditionalSstaremet
#if,  else, elif
#syntex:
"""
if(condition):
    statement1
elif(condition):
    statement2
else(condition):
    statement3  """
            
#example
"""
Light=input("Light color:")
if(Light=="red"):
    print("stop")
elif(Light=="yellow"):
    print("look")
elif(Light=="green"):
    print("go")
else:
    print("Light is broken")
"""


#example
"""
marks=int(input("marks:"))
if(marks<=33):
    print("Fail")
elif(marks>=34 and marks<=59):
    print("2nd division pass")
elif(marks>=60 and marks<=100):
    print("1st division pass")
"""


#conditional statement

#single line if #syntax: <var>=<val1>if<condition>else<val2>
#example
"""
Age=int(input("Age:"))
Age="Yes , you are eligible" if Age>=18 else "No , you are not eligible"
print(Age)
"""

#example
"""
Food=input("food:")
print(("sweet")if Food=="cake" or Food=="mango" else print("notsweet"))
"""

#clever if / Ternary Operator

#syntex:  <var1>=(false_val , true_val)  <condtion>
#example
Age=int(input("Age:"))
Age=("sorry, you are not eligable" , "congrulation, you are eligable") [Age>=18]
print(Age)

