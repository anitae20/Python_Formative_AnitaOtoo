from assignment import Homework, Exam
from grade_tracker import GradeTracker


print("*******STUDENT GRADES TRACKER********")
print("  ")

def show_menu():
    #the above display the options available to the user all together

    print("*******MENU*******")
    print("1. Add homework")
    print("2. Add exam")
    print("3. List assignments")
    print("4. Filter assignments")
    print("5. Show summary")
    print("0. Exit")
    print("******************")


def  get_assignment_details():
        #Asking the user for the informatiion needed to create an assignment
        subject = str(input("Enter subject: "))
        title = str(input("Enter the Title: "))
        score = float(input("Enter score: "))
        max_score = float(input("Enter your maximum score: "))
        #this keeps asking until the score is withing the aximum so that i do not get error 

        while score < 0 :
            print("Score cannot be negative.")
            score = float(input("Enter score again: "))

            max_score = float(input("Enter maximum score: "))

        while max_score <= 0:  #condition to make sure that maximum score is not less than zero
            print("Maximum score must be greater than zero")
            max_score = float(input("Enter maximum score again: "))


        while score > max_score:
            print("Score cannot be greater than the maximum score. ")
            score = float(input("Enter score again: "))

        #ask user for due date
        due_date = input("Enter due date (YYYY-MM-DD): ")

        return subject, title ,score ,max_score,due_date  #I return the information so I can use it to create the assignment



def main():

    # Create one GradeTracker object to store all assignments during this program session
    tracker = GradeTracker()

    option = ""

    # Keep showing the menu until the user chooses 0.
    while option != "0":
        
        show_menu()

        option = input("Enter your preferred option from the menu above: ")

        if option == "1":
            # Get the information for a homework assignment.
            subject, title, score, max_score, due_date = get_assignment_details()

            # Create a Homework object using the information entered.
            assignment = Homework(subject,title,score,max_score,due_date)
            
                

            # Store the homework in the GradeTracker list.
            tracker.add_assignment(assignment)

            print("Homework has been added successfully.")

        elif option == "2":
            # Get the information for an exam assignment.
            subject, title, score, max_score, due_date = get_assignment_details()

            # Create an Exam object using the information entered.
            assignment = Exam(subject,title,score,max_score,due_date)
               
            
            # Store the exam in the GradeTracker list.
            tracker.add_assignment(assignment)

            print("Exam has been added successfully.")

        elif option == "3":
            # Check if there are assignments before trying to list them.
            if len(tracker.assignments) == 0:
                print("Please add an assignment first.")
            else:
                tracker.list_assignments()

        elif option == "4":
            # Check if there are assignments before filtering.
            if len(tracker.assignments) == 0:
                print("Please add an assignment first.")
            else:
                tracker.filter_assignments()

        elif option == "5":
            # Check if there are assignments before showing the summary.
            if len(tracker.assignments) == 0:
                print("Please add an assignment first.")
            else:
                tracker.show_summary()

        elif option == "0":
            print("You are out of the tracker. Thank you for using the Student Grade Tracker!")

        else:
            # Handle a menu choice that does not exist.
            print("Invalid input. Kindly select an option from the menu.")


if __name__ == "__main__":
    main()
      





