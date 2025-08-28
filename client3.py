import sys
sys.path.append("C:/Users/BhargaviM/Desktop/Testing/PythonProgramming/Python-basics/Packages/PackA")
sys.path.append("C:/Users/BhargaviM/Desktop/Testing/PythonProgramming/Python-basics/Packages/PackB")

import empmodule
empobj = empmodule.Employee(100,'John',20000)
empobj.displayemp()

import stumodule
stuobj = stumodule.Student(101,'Johny',10)
stuobj.displaystu()



