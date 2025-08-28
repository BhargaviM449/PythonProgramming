# import sys
# sys.path.append('C:/Users/BhargaviM/Desktop/Testing/PythonProgramming/Python-basics/Packages/package1')
# sys.path.append('C:/Users/BhargaviM/Desktop/Testing/PythonProgramming/Python-basics/Packages/package1/package2')
# import mod1
# import mod2
#
# mod1.display()
# mod2.show()

#Approach 2
import sys
sys.path.append('C:/Users/BhargaviM/Desktop/Testing/PythonProgramming/Python-basics/Packages/package1')
sys.path.append('C:/Users/BhargaviM/Desktop/Testing/PythonProgramming/Python-basics/Packages/package1/package2')

from mod1 import *
from mod2 import *

display()
show()
