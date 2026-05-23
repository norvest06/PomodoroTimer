from PyQt5.QtWidgets import * 
from PyQt5 import QtCore, QtGui
from PyQt5.QtGui import * 
from PyQt5.QtCore import * 
import sys
from datetime import datetime
import winsound
from time import sleep

short_rest_counter = 0
long_rest_counter = 0
POMODORO_DURATION = 1500
SHORT_REST_DURATION = 300
LONG_REST_DURATION = 900

def secs_to_minsec(secs: int):
    mins = secs // 60
    secs = secs % 60
    minsec = f"{mins:02}:{secs:02}"
    return minsec


class Window(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Python ")
        self.setGeometry(100, 100, 400, 600)
        self.UiComponents()
        self.show()

    def UiComponents(self):
        self.count = POMODORO_DURATION
        self.start = False
        self.pause = False

        button = QPushButton("Set time", self)
        button.setGeometry(125, 100, 150, 50)
        button.clicked.connect(self.get_minutes)

        self.label = QLabel(f"{str(secs_to_minsec(self.count))}", self)
        self.label.setGeometry(100, 200, 200, 50)
        self.label.setStyleSheet("border : 1px solid black") # setting border to the label
        self.label.setFont(QFont('Times', 15))
        self.label.setAlignment(Qt.AlignCenter) # setting alignment to the label
        # self.label.setText(str(secs_to_minsec(self.count)))

        self.status = QLabel("", self)
        self.status.setGeometry(175, 153, 200, 50)
        self.status.setFont(QFont('Times', 15))

        start_button = QPushButton("Start", self)
        start_button.setGeometry(125, 350, 150, 40)
        start_button.clicked.connect(self.start_action)

        pause_button = QPushButton("Pause", self)
        pause_button.setGeometry(125, 400, 150, 40)
        pause_button.clicked.connect(self.pause_action)

        skip_button = QPushButton("Skip", self)
        skip_button.setGeometry(125, 450, 150, 40)
        skip_button.clicked.connect(self.skip_action)

        reset_button = QPushButton("Reset", self)
        reset_button.setGeometry(125, 500, 150, 40)
        reset_button.clicked.connect(self.reset_action)

        timer = QTimer(self)
        timer.timeout.connect(self.showTime)
        # update the timer every 1000 milliseconds (1 second)
        timer.start(1000)

    def showTime(self):
        if self.start:
            self.count -= 1
            self.label.setText(str(secs_to_minsec(self.count)))

            if self.count == 0:
                self.start = False

                # if short break then if long break then
                

    # method called by the push button
    def get_minutes(self):
        self.start = False

        # getting seconds and flag
        minutes, done = QInputDialog.getInt(self, 'Set time', 'Enter minutes:')

        if done:
            self.count = minutes * 60
            self.label.setText(str(secs_to_minsec(self.count)))

    def start_action(self):
        self.start = True
        
        if not self.pause:
            self.status.setText("Work")
        else:
            self.status.setText("Break")

        if self.count == 0:
            self.start = False
            
    def pause_action(self):
        self.start = False
        self.status.setText("Paused")

    def skip_action(self):
        self.start = False

        # if short break then if long break then

    def reset_action(self):
        self.start = False

        self.count = POMODORO_DURATION
        self.label.setText(str(secs_to_minsec(self.count)))

    def break_noise(self):
        winsound.Beep(frequency=1500, duration=1000)
    
    def short_rest(self):
        global short_rest_counter
        short_rest_counter += 1

        self.pause = True
        self.start = True
        
        self.status.setText("Break")
        self.break_noise()
        
        self.count = SHORT_REST_DURATION
        self.label.setText(str(secs_to_minsec(self.count)))

    def long_rest(self):
        global long_rest_counter
        long_rest_counter += 1

        self.pause = True
        self.start = True

        self.label.setText("Break")
        self.break_noise()

        self.count = LONG_REST_DURATION
        self.label.setText(str(secs_to_minsec(self.count)))


App = QApplication(sys.argv)

window = Window()

# start the app
sys.exit(App.exec())