# 21-2-26   DAY-30

#                                                                          SUPER()

# Used to call parent constructor.

# THE SUPER() FUNCTION IS USED TO CALL METHODS FROM PARENT CLASS INSIDE A CHILD CLASS, IT HELPS IN METHOD OVER-RIDING CONSTRUCTOR CHAINING AND AVOIDS DIRECTLY USING THE PARENT CLASS NAME.

# without super()-raises error
'''class parent():
    def __init__(self,name):
        self.name=name
        print("Parent Constructor")

class child(parent):
    def __init__(self,name,age):
        #super().__init__(name)
        self.age=age
        print("Child Constructor")


obj1=child("Hani",23)
print(obj1.name)
print(obj1.age)'''


# with super()
'''class parent():
    def __init__(self,name):
        self.name=name
        print("Parent Constructor")

class child(parent):
    def __init__(self,name,age):
        super().__init__(name)
        self.age=age
        print("Child Constructor")


obj1=child("Hani",23)
print(obj1.name)
print(obj1.age)'''


#                                                                          BUILT-IN FUNCTION()

# PRINT(),SUM(), LEN(), RANGE(), MAX(), MIN(), POW(), TYPE(), DIR(), INPUT()
'''print("a")
print(len([1,2,3,4,5]))
for i in range(5):
      print(i,end=" ")
print(max([1,2,3,4,5]))
print(min([1,2,3,4,5]))
print(pow(2,2))
print(type(4))
a=4
print(dir(a))# collection of files
print(input("name:"))
a=4
b=5
print(sum([1,2,3,4,5]))'''


#                                                                        FROMKEYS() 

'''a="Manju"
print(a)
print(list(a))
print(tuple(a))
print(set(a))
#print(dict(a))

b=dict.fromkeys(a) # it prints none as it's value
print(b)

c=dict.fromkeys(a,"Hani")
print(c)

c["H"]="hello"
print(c)'''


#                                                                       EVALUATE()

# It is a built-in function that evaluates a string as a Python expression and returns the result.

'''a=int(input("A:"))
b=int(input("B:"))
print(a+b)

while True:
    a=float(input("A.:"))
    b=float(input("B.:"))
    print(a+b)

while True:
    a=input("a=")
    b=input("b=")
    print(a+b)

while True:
    a=eval(input("A="))
    b=eval(input("B="))
    print(a+b)'''


#                                                                       ENUMERATE()

# IT GIVES COUNTER TO THE COLLECTION

# IF LARGE DATA NEEDS COUNTING USE ENUMERATE

'''names=["MANJU","STEPHAN","HANI","BABLOO","CANDY"]
for i in range(len(names)):
    #print(i)
    print(i,names[i])


a=dict(enumerate(names))
print(a)

b=list(enumerate(names,100))
print(b)

c=set(enumerate(names))
print(c)'''


#                                                                   ZIP()

# WE CAN COMBINE MULTIPLE COLLECTIONS INTO ONE COLLECTION

a=[10,20,30,40,50]
names=["MANJU","STEPHAN","HANI","BABLOO","CANDY"]
print(a+names)

'''b=zip(a,names) # it prints <zip object at 0x00000282929A31C0> because, datatype is needede
print(b)'''

c=list(zip(a,names))
print(c)

c=tuple(zip(a,names))
print(c)

c=set(zip(a,names))
print(c)

c=dict(zip(a,names))
print(c)
