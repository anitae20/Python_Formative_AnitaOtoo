#tracker header 
print("*******STUDENT GRADES TRACKER********")
#a function that display the student grader menu provided
print("Welcome to my Student Grade Tracker!")
print("Please do well to select an option from the menu below: ")

def show_menu():
    print("1.Add Assignment")
    print("2.List Assignment")
    print("3.Filter Assignment")
    print("4.Grade Summary")
    print("0.Exit")  




class Assignment:
    def __init__(self, subject,title ,score ,maximum_score):
        self.subject = subject
        self.title = title 
        self.score = score 
        self.maximum_score = maximum_score

def add_assignment():
        subject = str(input("Enter the assignment subject: "))
        title = str(input("Enter the title of the assignment: "))
        score = float(input("Enter score: "))
        maximum_score = float(input("Enter your maximum score: "))
#adding due date 
        assignment = Assignment(subject, title ,score,maximum_score)

        return assignment # adding children class





class GradeTracker:
    def __init__(self):
          self.assignments = []

    def add_assignment(self ,assignment):
        self.assignments.append(assignment) #adding the assignments to the list

    def list_assignments(self):
        for assignment in self.assignments:
              print("Subject:",assignment.subject)
              print("Title:",assignment.title)
              print("Score:",assignment.score)
              print("Maximum_score:",assignment.maximum_score)

    def filter_assignments(self):
        subject = input("Enter the subject to filter by: ") 

        for assignment in self.assignments:
            if assignment.subject == subject:
                print("Subject:",assignment.subject)
                print("Title:",assignment.title)
                print("Score:",assignment.score)
                print("Maximum_score:",assignment.maximum_score)

    def grade_summary(self):
        if len(self.assignments) == 0:
            print("Please add an assignment first.")
            return

        
        total_score = 0
        total_maximum_score = 0

        for assignment in self.assignments:
            total_score += assignment.score 
            total_maximum_score +=assignment.maximum_score 
        percentage = (total_score/total_maximum_score)*100

        print("Total Score:", total_score)
        print("Total Maximum Score:",total_maximum_score)
        print("Overall Percentage:",percentage,"%")



              
tracker = GradeTracker()  #tracker puts/stores the information 

option = ""

while option != "0":
    show_menu()


    option = input(" Enter your preferred option(1,2,3,4,0) from the menu: ")
    if option =="1":
       assignment = add_assignment()
       tracker.add_assignment(assignment)
       print("Assignment has been added successfully")

    elif option =="2":
        if len(tracker.assignments) == 0:
            print("Please add an assignment first.")
        else:
            tracker.list_assignments()
    elif option =="3":
        if len(tracker.assignments) == 0:
            print("Please add an assignment first.")
        else:
            tracker.filter_assignments()

    elif option =="4":
        if len(tracker.assignments) == 0:
            print("Please add an assignment first.")
        else:
            tracker.grade_summary()

    elif option =="0":
       print("You are out of the tracker,thank you for using the Student Grade Tracker!")

    else:
        print("Invalid Input,Kindly select options from menu")

    
    