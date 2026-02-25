class bank():
    roi = 4
    name="jk"                #---> class method

    def __init__(self,name):
        self.name= name
 

    def hello(self):         #---> object 
        print("hello")

    @classmethod
    def hello_class(cls):
        print("Hello!,World")

    @staticmethod            #--->decorative
    def display():
        print("welcome")

    def __add__(self,other):
        print("hello")
        return True

    def docstprint(val):
        return val.__doc__
    
print(docstprint(list))




    
obj1 =bank(10)
obj2 =bank(23)
a=obj1+obj2
##obj = bank("asdfd")                  #----> object method
##obj.uname="asdasdfmnbvcpghl"
##bank.hello(obj)
##bank.hello_class()

##obj.hello()
##obj.hello_class()
##obj.display()




# Types of Inheritence
##single inheritence
##multiple inheritence
##multi-linw inheritence
##hybrid inheritence
##hierarchical inheritence



#Duck Typing, Method Overloading, zip function,magic method



