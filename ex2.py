class MATH_FUNC:

    def __init__(self,a,b): # we made variables global
        self.a=a
        self.b=b
    def add(self,c):
        return(self.a+self.b+c)
    def mul(self):
        return(self.a*self.b)

if __name__=="__main__":
    addition=MATH_FUNC(5,4).add(2)
    multi=MATH_FUNC(5,4).mul()

    print('addition :', addition)
    print('multi :', multi)