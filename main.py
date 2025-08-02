"""
   here i want to import my ex2 pythin file and MATH_FUNC class
"""
from ex2 import MATH_FUNC
print(dir(MATH_FUNC))
obj=MATH_FUNC(100,200)
add_ans=obj.add(300)
print(add_ans)