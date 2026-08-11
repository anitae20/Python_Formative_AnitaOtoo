#tracker header 
print("*******STUDENT GRADES TRACKER********")
#a function that display the student grader menu provided
print("Welcome to my Student Grade Tarcker!")
print("Please do well to select an option from the menu below: ")

def show_menu():
    print("1.Add Assignment")
    print("2.List Assignment")
    print("3.Filter Assignment")
    print("4.Grade Summary")
    print("5.Exit")


class Assignment:
    def __init__(self, subject,title ,score ,maximum_score):
        self.subject = subject
        self.title = title 
        self.score = score 
        self.maximum_score = maximum_score

def add_assignment():
        subject = input("Enter the assignment subject: ")
        title = input("Enter the title of the assignment: ")
        score = float(input("Enter score: "))
        maximum_score = float(input("Enter your maximum score: "))

        assignment = Assignment(subject, title ,score,maximum_score)

        return assignment

show_menu()

choice = input("Enter your prefered option(1,2,3,4,0) from the menu: ")
if choice =="1":
    assignment = add_assignment()
    print("Assignment has been added successfully")



class Grade_tracker:
    def __init__(self):
          self.assignments = []
    def retrieve_assignment_input(self ,assignment):
        self.assignment.append(assignment) #adding the assignments to the list

    assignment = retrieve_assignment_input()