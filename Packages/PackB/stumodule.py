class Student:
    def __init__(self,stuid,studentname,grade):
        self.stuid = stuid
        self.studentname = studentname
        self.grade = grade

    def displaystu(self):
        print(self.stuid, self.studentname, self.grade)