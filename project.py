import json
from time import sleep

import validators
import datetime
def main():
    #call the tracker
    tracker = input("what tracker do you want? ")
    tracker = Tracker()
    #what does the user want to do
    while True:
        what = input("Choose: (Using number prefix)\n"
                     "1. add_application\n"
                     "2. search_applications\n"
                     "3. update_application\n"
                     "4. delete_application\n"
                     "5. view_application\n"
                     "6. save_application\n"
                     "7. saved_applications\n"
                     "8. Exit\n"
                     "Your choice: ")
        if what == '1':
            tracker.add_application()
        elif what == '2':
            tracker.search_application()
        elif what == '3':
            tracker.update_application()
        elif what == '4':
            tracker.delete_application()
        elif what == '5':
            tracker.view_application()
        elif what == '6':
            tracker.save_application()
        elif what == '7':
            tracker.saved_applications()
        elif what == '8':
            print("GOODBYE!!👋")
            break
        else:
            print("Invalid choice")


class Application:
    """creates application objects"""
    def __init__(self,company,position,status,date_applied,deadline,location,job_link,notes):
        self.company=company
        self.position=position
        self.status= status
        self.date_applied = date_applied
        self.deadline = deadline
        self.location = location
        self.job_link = job_link
        self.notes = notes

    def __str__(self):
       return (f"Company :{self.company}, " 
                f"Position : {self.position}, "
                f"Status : {self.status}, "
                f"Date_applied : {self.date_applied}, "
                f"Deadline : {self.deadline}, "
                f"location : {self.location}, "
                f"job_link : {self.job_link}, "
                f"notes : {self.notes} ")

    def Dictionary(self):
        return {"Company" :self.company,
                "Position" : self.position,
                "Status" : self.status,
                "Date_applied" : self.date_applied,
                "Deadline" : self.deadline,
                "location" : self.location,
                "job_link" : self.job_link,
                "notes" : self.notes}


class Tracker:
    ''' track the application'''
    def __init__(self):
        self.applications= []

    def __str__(self):
        return f"{self.applications}"

    def add_application(self):
        a = input("Company: ")
        b = input("Position: ")
        c = input("Status: ")
        d = input("Date_applied(yyyy-mm-dd): ")
        while True:
            try:
               year, month, day = d.split("-")
               if datetime.date(int(year), int(month), int(day)):
                 break
               else:
                d = input("Date_applied(yyyy-mm-dd): ")
            except ValueError:
                d = input("Date_applied(yyyy-mm-dd): ")
        e = input("Deadline(yyyy-mm-dd): ")
        while True:
            try:
               year, month, day = e.split("-")
               if datetime.date(int(year), int(month), int(day)):
                 break
               else:
                e = input("Deadline(yyyy-mm-dd): ")
            except ValueError:
                d = input("Date_applied(yyyy-mm-dd): ")
        f = input("location: ")
        g = input("job_link: ")
        while True:
            if validators.url(g):
               break
            else:
                g = input("job_link: ")
        h = input("notes: ")

        app = Application(a,b,c,d,e,f,g,h)
        self.applications.append(app)


    def view_application(self):
        if self.applications == []:
            print("No applications started")
        else:
            for application in self.applications:
              print(application)


    def search_application(self):
        if self.applications == []:
            print("No applications started")
        else:
            pany = input("Company name: ")
            for application in self.applications:
              if pany == application.company:
                print(application)

    def update_application(self):
        if self.applications == []:
            print("No applications started")
        else:
          update = input("What's the Company name of the application you want to update? ")
          title = input("What do you want to change(by number prefix)? \n"
                      "1. Company\n"
                      "2. Position\n"
                      "3. Status\n"
                      "4. Date_applied\n"
                      "5. Deadline\n"
                      "6. location\n"
                      "7. job_link\n"
                      "8. notes\n"
                      "Choose: ")
          change = input("New info: ")
          for application in self.applications:
            if update == application.company:
               if title == "1":
                  application.company = change
               elif title == "2":
                  application.position = change
               elif title == "3":
                  application.status = change
               elif title == "4":
                  application.date_applied = change
               elif title == "5":
                  application.deadline = change
               elif title == "6":
                  application.location = change
               elif title == "7":
                  application.job_link = change
               elif title == "8":
                  application.notes = change
            print(self.applications)

    def delete_application(self):
        if self.applications == []:
            print("No applications started")
        else:
            delete = input("What's the Company name of the application you want to delete? ")
            for application in self.applications:
              if delete == application.company:
                self.applications.remove(application)
    def save_application(self):
        if self.applications == []:
            print("No applications started")
        else:
            Application = []
            for application in self.applications:
               Application.append(application.Dictionary())
               with open("Application.json","w") as storage:
                  json.dump(Application, storage ,indent = 4)

    def saved_applications(self):
        with open("Application.json","r") as file:
            data = json.load(file)
        self.applications.clear()
        for application in data:
            saved = Application(application["Company"],application["Position"],
            application["Status"],application["Date_applied"],application["Deadline"],
            application["location"],application["job_link"],application["notes"])
            self.applications.append(saved)






if __name__=="__main__":
    main()












