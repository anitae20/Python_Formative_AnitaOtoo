#tracker header 
print("*******STUDENT GRADES TRACKER********")


#a function that display the student grader menu provided
def show_menu():
    print("1.Add Assignment")
    print("2.List Assignment")
    print("3.Filter Assignment")
    print("4.Grade Summary")
    print("5.Exit")
class Assignment:
    def __init__(self, subject):
        self.subject = subject

assignment_1 = Assignment("Mathematics")

print(assignment_1.subject)