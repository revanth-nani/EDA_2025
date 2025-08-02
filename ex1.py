
"""
step-1: first we need to add a class
        add and mul now under class there are called methods
step-2: include self in each method inside brackets
step-3: call the variable using self : self.variable
step-4: call the class object


"""
class MATH_FUNC:
    def add(self,a,b):
         c=a+b
         return(c)
    def mul(self,a,b):
        c=a*b
        return(c)


obj=MATH_FUNC()
addition=obj.add(10,20)
multi=obj.mul(5,4)

print('addition:' ,addition)
print('multi:', multi)