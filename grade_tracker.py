from assignment import Assignment, Homework, Exam # using module to import childs of the parent class assignment.

class GradeTracker: #store all assignment object in one list
    def __init__(self):
          self.assignments = []

    def add_assignment(self ,assignment):
        self.assignments.append(assignment) #adding the assignments to the list

    def display_assignment(self,assignment): #Display all the information about one assignment
        print("------------------------------------")
        print("Subject:", assignment.subject)
        print("Title:", assignment.title)
        print("Score:", assignment.score)
        print("Maximum Score:", assignment.max_score)
        print("Due Date:", assignment.due_date)
        print("Type:", assignment.type)


    def list_assignments(self):
        #Go through each assignment and display its information.
        for assignment in self.assignments:
            self.display_assignment(assignment)
           

    def filter_assignments(self):#asking the user what they want to filter by 
        print("1.Filter by subject")
        print("2.Filter by type")
        print("3.Filter by month")

        choice = input("Choose a filter: ")
        if choice == "1":
            subject = input("Enter the subject: ")

            for assignment in self.assignments:
                if assignment.subject.lower() ==subject.lower(): 
                     #introduces lower() makes both value lowercase so "Maths" and "math" are treates the same .
                    self.display_assignment(assignment)

        elif choice =="2":
            assignment_type = input("Enter type (homework/exam): ")

            for assignment in self.assignments:
                if assignment.type.lower() == assignment_type.lower():
                    self.display_assignment(assignment)


        elif choice == "3":
            month = input("Enter month(YYY-MM-DD): ")
            #check each assignment to find the ones matching the user's filter.

            for assignment in self.assignments:
                if assignment.due_date.startswith(month):
                #startswith() checks whether the due date begins with the month entered by the user, such as "2025-10"
             
                   self.display_assignment(assignment)

        else: # Informs the user when they enter a filter option that does not exist
            print("Invalide filter choice")

        


    def show_summary(self):
        if len(self.assignments) == 0:
            print("Please add an assignment first.")
            return

        
        total_score = 0
        total_max_score = 0
        #Here is a dictionary that stores the total score and maximum score for each subject.
        subject_totals = {}


        highest_assignment =self.assignments[0] #use the first assignment as the starting point for both highest and lowest
        lowest_assignment = self.assignments[0]  #them will compare the remaining assignment with it to find the actual highest and lowest.

        #Add the scores and maximum scores of all assignments.

        for assignment in self.assignments:
            subject = assignment.subject # introduced this to get the subject of the current assignment

            if subject not in subject_totals:  #I use "not in" to check if the subject is not already in the dictionary.
                subject_totals[subject] = [0, 0] #if subject not in subject_totals:  #I use "not in" to check if the subject is not already in the dictionary.

            # this add the assignment score to the total score for that subject.
            subject_totals[subject][0] += assignment.score

            # this add the maximum score to the total maximum score for that subject.
            subject_totals[subject][1] += assignment.max_score


            
            total_score += assignment.score #added each assignment's score and maximum  score to get the totals.
            total_max_score +=assignment.max_score 

        

            #comparing score to find the highest scoring assignment.
            if assignment.score > highest_assignment.score:
                highest_assignment = assignment


            #I compare each score with the current lowest score
            if assignment.score < lowest_assignment.score: 
               lowest_assignment = assignment

        


        percentage = (total_score/total_max_score) * 100

        print("\n Highest Scoring Assignment:")
        self.display_assignment(highest_assignment)
 

        print("\nLower Scoring Assignment:")
        self.display_assignment(lowest_assignment)


        print(f"Total Score:{ total_score}")
        print("Total Max Score:",total_max_score)
        print("Overall Percentage:{:.2f} %".format(percentage)) #I use .2f to make percentage display with two decimal places.


        print("Subject Averages: ")

        for subject in subject_totals: #go through each subject so i can calculate its percentage
        
            total = subject_totals[subject][0] #this gets the total score for the current subject.
            maximum = subject_totals[subject][1] #gets the total maximum score for the current subject.

            subject_percentage = (total/maximum) * 100 #calculate the subject of the current price
            print("{}: {:.2f} %" .format(subject, subject_percentage))
  


    