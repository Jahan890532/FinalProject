from PyQt6.QtGui import QColor
from PyQt6.QtWidgets import *
from gui import *
import csv
class Logic(QMainWindow, Ui_MainWindow):
    '''
    Creates a class called Logic that imports QMainWindow and UI_Mainwindow, which are necessary to allow our gui.py
    code to be edited while providing a window Layout with QMainWindow. Now, we can access our GUI widgets directly
    using self.(variablename).
    '''
    #12, files.pdf Lecture page 16, lab 4.
    #Debugging (changing from r to w) realized through AI assistance. Load was in write mode, when it should have been read.
    def load_from_csv(self) -> None:
        '''
        Loads the csv into self.voter_list so we can keep track of who voted
        '''
        with open('voter_data.csv', 'r', newline = '') as csv_file:
            content = csv.reader(csv_file, delimiter = ',')
            for line in content:
                self.voter_list.append(line)
    def __init__(self) -> None:
        '''
        the init function ensures that all our instance variables that belong to the Logic class are actually created
        and usable. Without init, none of these variables get stored in the Logic class. It's also neeeded to set up
        the UI in line 32.
        '''
        #Init function and things below were inspired by the Graphical user interface lecture, page 21
        self.python_votes = 0
        self.java_votes = 0
        super().__init__()
        self.voter_list = [] #made with Pycharm suggestion
        self.setupUi(self)
        self.load_from_csv()
        #Copied from line 35 and 40
        self.python_counter.setText(f'Votes: {self.python_votes}')
        self.java_counter.setText(f'Votes: {self.java_votes}')
        self.determiner_1 = False
        self.determiner_2 = False
        self.vote_button.clicked.connect(self.submit_vote)
        self.lineEdit.setPlaceholderText("Enter user ID")
        self.candidate_profile.hide()
        self.python_candidate.clicked.connect(self.candidate_profiles)
        self.java_candidate.clicked.connect(self.candidate_profiles)
    def submit_vote(self) -> None:
        '''
        Establishes checks for proper input validaiton  and gives python or java a vote depending on which button the
        candidate clicked when they hit the submit button. Then, it takes the result of the vote and stores it in voter_data.csv
        '''
        self.determiner_1 = False
        self.determiner_2 = False
        user_id = self.lineEdit.text().strip().lower()
        if not self.validate_id(user_id):
            return
        self.vote_submission(user_id)




    def validate_id(self, user_id: str) -> None:
        '''
        Establishes checks for proper input validation for SSN by preventing inputs not equal to len(9) and
        checking the voter_data.csv list for duplicates. Then, it changes the boolean color determiners depending
        on if a user input is valid or invalid.
        :param user_id:
        :return:
        '''
        if user_id == "":
            self.vote_status.setText("NO ID ENTERED")
            self.determiner_1 = True
            self.color_determiner()
            return False
        
        valid_id = user_id.isdigit() and len(user_id) == 9

        if not valid_id:
            self.vote_status.setText("You Need to enter your SSN")
            self.determiner_1 = True
            self.color_determiner()
            return False

        for prevent_duplicates in self.voter_list:
            if prevent_duplicates[0] == user_id:
                self.vote_status.setText("You Already Voted!")
                self.determiner_1 = True
                self.color_determiner()
                return False
        return True #If it passes all of the following checks, it won't exit the function in submit_vote.


    def vote_submission(self, user_id: str) -> None:

        if self.python_candidate.isChecked():
            self.determiner_2 = True
            self.color_determiner()
            self.python_votes += 1
            self.vote_status.setText("Successfully voted for Python Candidate")
            self.python_counter.setText(f'Votes: {self.python_votes}')
            self.voter_list.append([user_id, "Python"])

        elif self.java_candidate.isChecked():
            self.determiner_2 = True
            self.color_determiner()
            self.vote_status.setText("Successfully voted for Java Candidate")
            self.java_votes += 1
            self.java_counter.setText(f'Votes: {self.java_votes}')
            self.voter_list.append([user_id, "Java"])
        else:
            self.vote_status.setText("No Vote Chosen")
            return
        self.color_determiner()
        self.write_to_csv()
        self.lineEdit.clear()

    def candidate_profiles(self) -> None:#Code generated from ChatGPT
        '''
        This function shows the candidate profiles of Java and Python by using a QStackedWidget that changes its
        index (page) when the user clicks the python or java radio button. Then, it shows that text with the .show() function.
        '''
        if self.python_candidate.isChecked():
            self.candidate_profile.setCurrentIndex(0)
            self.candidate_profile.show()
        elif self.java_candidate.isChecked():
            self.candidate_profile.setCurrentIndex(1)
            self.candidate_profile.show()

    def color_determiner(self)-> None:  #This function was inspired by the post with 28 upvotes on this website:  https://stackoverflow.com/questions/2749798/qlabel-set-color-of-text-and-background
        '''
        This changes the back ground color of the vote_status button, which displays right underneath the submit button, depending on the result of the user input.
        ALl valid user inputs result in a green text, while invalid inputs result in a red text.
        '''
        if self.determiner_1:
            color = QColor("red")
            self.vote_status.setStyleSheet("QLabel {background-color : %s }" % color.name())
        elif self.determiner_2:
            color = QColor("green")
            self.vote_status.setStyleSheet("QLabel {background-color : %s }" % color.name())

    def write_to_csv(self)-> None:
        '''
        This function writes the candidate profiles to a csv file.
        '''
        #Code structure repurposed from youtube video: https://www.youtube.com/watch?v=MGes28nDERk&t=64s
        with open('voter_data.csv', 'w', newline = '') as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(['USER ID', 'Candidate Chosen'])
            writer.writerows(self.voter_list)
















