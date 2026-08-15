class Assignment: #Assignment being the parent class 
    def __init__(self, subject,title ,score ,max_score,due_date,assignment_type):
        self.subject = subject
        self.title = title 
        self.score = score 
        self.max_score = max_score
        self.due_date = due_date
        self.type = assignment_type

class Homework(Assignment): #Homwork child of the parent class Assignment 
    def __init__(self,subject,title,score,max_score,due_date): #using the parent Assignment class to set the common information.
        super().__init__(subject,title ,score,max_score,due_date,"homework") #"homework" shows this object as a homework assignment.


#Exam child of the parent class Assignment
class Exam(Assignment): 
    def __init__(self ,subject,title ,score ,max_score,due_date):  #using the parent assignment class to send common information to the parent class.
        super().__init__(subject, title ,score,max_score ,due_date ,"exam") # "exam" identifies this objects as an exam assignment.
#super().__init__ to help access the parent methods of parent class


homework = Homework("Maths", "Algebra", 80, 100, "2026-08-15")

print(homework.type)