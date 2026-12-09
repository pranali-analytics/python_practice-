class Student:
    def set_Data(self, name, marks):
        self.name = name
        self.marks = marks
        
    def display(self):
        print("name:", self.name)
        print("marks:", self.marks)
        
s1 = Student()
s1.set_Data("pranali", 90)

s2 = Student()
s2.set_Data("tanisha", 91)

s3 = Student()
s3.set_Data("shruti", 92)
 
 
s1.display()
s2.display()
s3.display()
 
 
#  print(s1.name())
#  print(s1.marks())
#  print(s2.name())
#  print(s2.marks())
#  print(s3.name())
#  print(s3.marks())
 

    


    

    