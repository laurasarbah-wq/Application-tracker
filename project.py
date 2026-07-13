import json
import validators
import datetime
def main():
    # application dashboard
    print("="*200)
    print(" "*65,"APPLICATION TRACKER")
    print("DASHBOARD")
    print("=" * 200)
    print("📊OVERVIEW")
    print("-" * 200)

    #call the tracker
    tracker = Tracker()
    #what does the user want to do
    while True:
        what = input("Choose: (Using number prefix)\n"
                     "1. Add application\n"
                     "2. Search applications\n"
                     "3. Update application\n"
                     "4. Delete application\n"
                     "5. View application\n"
                     "6. Save application\n"
                     "7. Saved applications\n"
                     "8. Sort\n"
                     "9. Filter\n"
                     "10. Exit\n"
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
            tracker.sort_application()
        elif what=='9':
            tracker.filter_application()
        elif what == '10':
            print("GOODBYE!!👋")
            break
        else:
            print("Invalid choice")


class Application:
    """creates application objects"""
    def __init__(self,company,position,status,deadline,location,job_link,notes):
        self.company=company
        self.position=position
        self.status= status
        self.deadline = deadline
        self.location = location
        self.job_link = job_link
        self.notes = notes

    def __str__(self):
       return (f"Company :{self.company}, " 
                f"Position : {self.position}, "
                f"Status : {self.status}, "
                f"Deadline : {self.deadline}, "
                f"location : {self.location}, "
                f"job_link : {self.job_link}, "
                f"notes : {self.notes} ")

    def Dictionary(self):
        return {"Company" :self.company,
                "Position" : self.position,
                "Status" : self.status,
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
        e = input("Deadline(yyyy-mm-dd): ")
        while True:
            try:
               year, month, day = e.split("-")
               if datetime.date(int(year), int(month), int(day)):
                 break
               else:
                e = input("Deadline(yyyy-mm-dd): ")
            except ValueError:
                e = input("Deadline(yyyy-mm-dd): ")
        f = input("location: ")
        g = input("job_link: ")
        while True:
            if validators.url(g):
               break
            else:
                g = input("job_link: ")
        h = input("notes: ")

        app = Application(a,b,c,e,f,g,h)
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
            search = input("What do you want to search by? \n"
                  "1. Company\n"
                  "2. Position\n"
                  "Choose: ")
            if search =="1":
                pany = input("Company name: ")
                for application in self.applications:
                    if pany == application.company:
                       print(application)
            elif search =="2":
                pos = input("Position: ")
                for application in self.applications:
                    if pos == application.position:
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
                      "4. Deadline\n"
                      "5. location\n"
                      "6. job_link\n"
                      "7. notes\n"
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
                  application.deadline = change
               elif title == "5":
                  application.location = change
               elif title == "6":
                  application.job_link = change
               elif title == "7":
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
            application["Status"],application["Deadline"],application["location"],
            application["job_link"],application["notes"])
            self.applications.append(saved)

    def sort_application(self):
        if self. applications==[]:
           print("No applications to sort")
        else:
           sort = input("Sort by:\n"
                     "1.Deadline\n"
                     "2.Status\n"
                     "Choose: ")
           if sort == "1":
               for application in self.applications:
                  print(application.company,"->",application.deadline)
           elif sort == "2":
               for application in self.applications:
                  print(application.company,"->", application.status)

    def filter_application(self):
        if self.applications==[]:
            print("No applications to filter")
        else:
            filter = input("Filter by:\n"
                           "1. Status\n"
                           "2. Position\n"
                           "3. Location\n"
                           "Choose:\n")
            if filter == "1":
                value = input("Filter by: ")
                for application in self.applications:
                    if value == application.status:
                        print(application.company, application.status)
            elif filter == "2":
                role = input("Role: ")
                for application in self.applications:
                  if role == application.position:
                        print(application.company, application.position)
            elif filter == "3":
                location = input("Location: ")
                for application in self.applications:
                   if location==application.location:
                        print(application.company, application.location)


if __name__=="__main__":
    main()












