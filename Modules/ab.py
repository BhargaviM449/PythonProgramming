import a
import b

obj = a.Animal()
obj.display()

obj1 = b.Bird()
obj1.display()

#Approach 2
from a import Animal
from b import Bird

obj2 = a.Animal()
obj2.display()
obj3 = b.Bird()
obj3.display()

