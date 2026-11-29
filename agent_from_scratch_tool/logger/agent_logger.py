import datetime 
import os 

class AgentLogger:
    def __init__(self):
        self.currFileName = f"log_{datetime.datetime.now().strftime("%d-%m-%Y__%H:%M:%S")}.txt"
        self.mode = "w"
    def log(self, message : str):
        try:
            with open(self.currFileName, self.mode) as f:
                f.write(f"{message}\n")
            self.mode = "a+"
        except Exception as e:
            print("Error", e)
    

        