class student:
    # def __init__(self):
    #      self.name = name
    #      self.roll_no = roll_no
    #      self.marks = marks
    #      self.course = course
      
      def setData(self):
          self.name = input("enter your name:")
          self.roll_no = int(input("enter your roll number:"))
          self.marks = float(input("enter your marks:"))
          self.course = input("enter your course:")
     
      def getData(self):
         print("name:", self.name)
         print("roll number:", self.roll_no)
         print("marks:", self.marks)
         print("course:", self.course)
         
student1 = student()
student2 = student()
student3 = student()

student.setData(student1)
student.setData(student2)
student.setData(student3)

student.getData(student1)
student.getData(student2)
student.getData(student3)

        