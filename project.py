import json
import validators
import datetime
def main():
    # call the tracker
    tracker = Tracker()

    # application dashboard
    print("="*200)
    print(" "*65,"APPLICATION TRACKER")
    print("DASHBOARD")
    print("=" * 200)
    print("📊 OVERVIEW")
    print("-" * 200)
    try:
        tracker.saved_applications()
        T = len(tracker.applications)
        print(f'Total Applications : {T}\n')
        na = 0
        for application in tracker.applications:
                if "Not Applied"== application.status:
                    na+=1
        print(f'Not Applied        : {na}')
        a = 0
        for application in tracker.applications:
            if "Applied" == application.status:
                a += 1
        print(f'Applied            : {a}')
        ur = 0
        for application in tracker.applications:
            if "Under Review" == application.status:
                ur += 1
        print(f'Under Review       : {ur}')
        i = 0
        for application in tracker.applications:
            if "Interview" == application.status:
                i += 1
        print(f'Interview          : {i}')
        r = 0
        for application in tracker.applications:
            if "Rejected" == application.status:
                r += 1
        print(f'Rejected           : {r}')
        o =0
        for application in tracker.applications:
            if "Offer" == application.status:
                o += 1
        print(f'Offer              : {o}')
        print("📈 STATISTICS")
        print("-"*200)
        print(f'Interview Rate     :{(float(i) / float(T)) * 100}%')
        print(f'Offer Rate         :{(float(o) / float(T)) * 100}%')
        print(f'Rejection Rate     :{(float(r) / float(T)) * 100}%')
        print("⏱️ UPCOMING DEADLINE(S)")
        print("-"*200)
        today = datetime.date.today()
        print(f"Today  : {today}")
        print("-" * 200)
        deadlines=[]
        for application in tracker.applications:
            year, month, day = application.deadline.split("-")
            deadline = datetime.date(int(year),int(month),int(day))
            deadlines.append(deadline)
            if deadline >= today and deadline==min(deadlines):
               print(f"Company            : {application.company}")
               print(f"Position           : {application.position}")
               print(f"Deadline           : {application.deadline}")
               print("-"*200)
        print("="*200)
    except FileNotFoundError:
        print("NO APPLICATIONS ADDED")
        print("-"*200)
        pass
    print("🗃️🗃️ MAIN MENU")
    print("-"*200)
#what does the user want to do
    unsaved_changes = False
    while True:
        what = input("Choose: (Using number prefix)\n"
                     "1. Add application\n"
                     "2. Search applications\n"
                     "3. Update application\n"
                     "4. Delete application\n"
                     "5. View application\n"
                     "6. Save application\n"
                     "7. Sort\n"
                     "8. Filter\n"
                     "9. Exit\n"
                     "Your choice: ")

        if what == '1':
            a = input("Company: ").title().strip()
            b = input("Position: ").title().strip()
            c = input("Status: ").title().strip()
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
            f = input("location: ").title().strip()
            g = input("job_link: ")
            while True:
                if validators.url(g):
                    break
                else:
                    g = input("job_link: ")
            h = input("notes: ")

            app = Application(a, b, c, e, f, g, h)
            tracker.add_application(app)
            unsaved_changes = True
        elif what == '2':
            print(tracker.search_application())
        elif what == '3':
            print(tracker.update_application())
            unsaved_changes = True
        elif what == '4':
            print(tracker.delete_application())
            unsaved_changes = True
        elif what == '5':
            print(tracker.view_application())
        elif what == '6':
            print(tracker.save_application())
            unsaved_changes = False
        elif what == '7':
            print(tracker.sort_application())
        elif what=='8':
            print(tracker.filter_application())
        elif what == '9':
            if unsaved_changes:
               print("Changes have not been saved \nApplication can be lost")
               sure = input("Do you still wish to exit?\n"
                            "1. Yes\n"
                            "2. Save and exit\n"
                            "Choose: ")
               if sure == "1":
                   print("GOODBYE!!👋")
                   break
               elif sure == "2":
                   tracker.save_application()
                   print("GOODBYE!!👋")
                   break

            else:
                print("GOODBYE!!👋")
                break
        else:
            print("Invalid choice")


class Application:
    """creates application objects"""
    def __init__(self,company,position,status,deadline,location,job_link,notes):
        self.company = company
        self.position = position
        self.status = status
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

    def add_application(self,x):
       self.applications.append(x)


    def view_application(self):
        if self.applications == []:
            return "No applications started"
        else:
            for application in self.applications:
              return application


    def search_application(self):
        if self.applications == []:
            return "No applications started"
        else:
            search = input("What do you want to search by? \n"
                  "1. Company\n"
                  "2. Position\n"
                  "Choose: ")
            if search =="1":
                pany = input("Company name: ").title().strip()
                for application in self.applications:
                    if pany == application.company:
                       return application
            elif search =="2":
                pos = input("Position: ").title().strip()
                for application in self.applications:
                    if pos == application.position:
                        return application

    def update_application(self):
        if self.applications == []:
            return "No applications started"
        else:
          update = input("What's the Company name of the application you want to update? ").title().strip()
          title = input("What do you want to change(by number prefix)? \n"
                      "1. Company\n"
                      "2. Position\n"
                      "3. Status\n"
                      "4. Deadline\n"
                      "5. location\n"
                      "6. job_link\n"
                      "7. notes\n"
                      "Choose: ")
          change = input("New info: ").title().strip()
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
            return self.applications

    def delete_application(self):
        if self.applications == []:
            return "No applications started"
        else:
            delete = input("What's the Company name of the application you want to delete? ")
            for application in self.applications:
              if delete == application.company:
                self.applications.remove(application)
                return self.applications
    def save_application(self):
        if self.applications == []:
            return "No applications started"
        else:
            Application = []
            for application in self.applications:
               Application.append(application.Dictionary())
               with open("Application.json","w") as storage:
                  json.dump(Application, storage ,indent = 4)
            return "Applications saved"

    def saved_applications(self):
        with open("Application.json","r") as file:
            data = json.load(file)
        self.applications.clear()
        for application in data:
            saved = Application(application["Company"],application["Position"],
            application["Status"],application["Deadline"],application["location"],
            application["job_link"],application["notes"])
            self.applications.append(saved)
            return self.applications

    def sort_application(self):
        if self. applications==[]:
           return "No applications to sort"
        else:
           sorted_list =[]
           sort = input("Sort by:\n"
                     "1.Deadline\n"
                     "2.Status\n"
                     "Choose: ")
           if sort == "1":
               for application in self.applications:
                   sorted_list.append(f'{application.company}->{application.deadline}')
               return sorted_list
           elif sort == "2":
               for application in self.applications:
                  sorted_list.append(f'{application.company}->{application.status}')
               return sorted_list

    def filter_application(self):
        if self.applications==[]:
            return "No applications to filter"
        else:
            filter_list =[]
            filter = input("Filter by:\n"
                           "1. Status\n"
                           "2. Position\n"
                           "3. Location\n"
                           "Choose:\n")
            if filter == "1":
                value = input("Filter by: ").title().strip()
                for application in self.applications:
                    if value == application.status:
                        filter_list.append(f'{application.company}, {application.status}')
                return filter_list
            elif filter == "2":
                role = input("Role: ").title().strip()
                for application in self.applications:
                  if role == application.position:
                      filter_list.append(f'{application.company}, {application.position}')
                      return filter_list
            elif filter == "3":
                location = input("Location: ").title().strip()
                for application in self.applications:
                   if location==application.location:
                       filter_list.append(f'{application.company}, {application.location}')
                       return filter_list
if __name__=="__main__":
    main()












