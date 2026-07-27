# Application Tracker

*A Python command-line application that helps students, graduates, and job seekers organise
and manage their internship and job applications from a single platform.*

# Dashboard Preview

##  Dashboard when no application has been created

![first launch](not_started.png)

## Dashboard when applications have been added

![Application Dashboard](started.png)

# Table of Contents

- [Overview](#overview)
- [Motivation](#motivation)
- [Features](#features)
- [User Workflow](#user-workflow)
- [Dashboard Design](#dashboard-design)
- [Software Architecture](#software-architecture)
- [Data Persistence](#data-persistence)
- [Input Validation](#input-validation)
- [Testing](#testing)
- [Challenges and Lessons Learned](#challenges-and-lessons-learned)
- [Future Improvements](#future-improvements)
- [Technologies Used](#technologies-used)
- [Installation](#installation)
- [Running the Project](#running-the-project)

# Overview

Application Tracker is a command-line application developed in Python
to simplify the process of tracking internship and job applications.

The application allows users to create, update, search, delete, sort,
and filter application records while storing them between sessions using JSON. 
In addition to managing application records, the program provides a dashboard that 
summarises application progress and highlights upcoming deadlines.

The project was built using object-oriented programming principles and 
focuses on creating an organised, reliable, and user-friendly way of 
managing a large number of applications.

# Motivation

The idea for this project came from seeing how many applications students 
often submit before receiving an offer. During my own university application process, 
I relied on spreadsheets to organise important information but still missed important deadlines.

Although spreadsheets are useful for recording information, they do not provide 
an overview of application progress or highlight upcoming deadlines in a meaningful way. 
I wanted to build a tool that would allow users to manage their applications from one place while 
making important information immediately visible.

# Features

Application Tracker currently supports the following functionality:

# Application Management

- Add new applications
- View saved applications
- Update existing applications
- Delete applications

Each application stores:

- Company name
- Position
- Application status
- Deadline
- Location
- Application link
- Notes


## Search
Applications can be searched using:

- Company name
- Position

## Organisation
Applications can be:

- Sorted by deadline
- Sorted by application status
- Filtered by status
- Filtered by position
- Filtered by location

# Dashboard

The dashboard provides:

- Total number of applications
- Number of applications in each status
- Interview rate
- Offer rate
- Rejection rate
- Nearest upcoming application deadline

# Data Storage

Application information can be saved locally using JSON, allowing users to continue 
managing their applications across multiple sessions.


# User Workflow

When the application is launched for the first time, 
the dashboard informs the user that no applications have been created and displays the main menu. 
Users can create a new application by entering details such as the company, 
position, application status, deadline, location, application link, and additional notes. 
Each new application is represented as an object and temporarily stored by the program.
Once the user chooses to save, all applications are written to a JSON file. 
The next time the application is opened, the saved data is loaded automatically, 
allowing users to continue from where they left off.
To prevent accidental data loss, the application checks for unsaved changes 
before exiting and allows the user to save their work before closing the program.

# Dashboard Design

The dashboard was introduced to improve the overall user experience.

The initial version of the application displayed only a menu. 
While functional, this required users to navigate the program before 
seeing any useful information about their applications.
To provide a clearer overview, the dashboard was redesigned to present 
important information immediately after the program starts.

The dashboard displays:
- Total applications
- Applications by status
- Interview rate
- Offer rate
- Rejection rate
- Upcoming deadlines
Presenting this information at launch allows users to quickly evaluate their current progress 
and remain aware of approaching deadlines without manually reviewing every application.

# Software Architecture
Application Tracker follows an object-oriented design centred around two classes.

## Application Class

The "Application" class represents a single internship or job application.
Each object stores all information associated with one application, 
including the company name, position, application status, deadline, location, application link, and notes.
Representing each application as an object groups related information together 
and allows each application to be treated as a single entity throughout the program.

## Tracker Class

The "Tracker" class manages the collection of application objects.
Its responsibilities include:
- 
- Adding applications
- Viewing applications
- Searching applications
- Updating applications
- Deleting applications
- Sorting applications
- Filtering applications
- Saving application data
- Loading saved application data

Separating these responsibilities keeps the code organised and makes the program 
easier to maintain and extend.

## Data Persistence

Application Tracker stores application records using a JSON file.
When a user creates an application, an "Application" object is added
to a temporary list managed by the "Tracker" class. At this stage, 
the application exists only while the program is running.
When the user saves their work, each "Application" object is converted into a 
dictionary before being written to the JSON file.
When the application starts again, the JSON data is read, 
converted back into "Application" objects, and restored to the Tracker, 
allowing users to continue working with previously saved applications.
If the program is run for the first time and no JSON file exists,
the dashboard informs the user that no applications have been created yet.

## Input Validation

To improve reliability, the application validates user input before accepting it.

### Date Validation

Application deadlines are validated using Python's "datetime" module. 
Rather than checking only the input format, the program verifies that 
the entered date actually exists, preventing impossible dates from being stored.

### URL Validation

Application links are validated using the "validators" library.
If an invalid URL is entered, the user is prompted to provide a valid one before the application is accepted.
Input validation helps ensure that stored application records remain accurate 
and reduces the possibility of incorrect deadlines or invalid application links.

# Testing

The project includes automated tests written with "pytest".
The test suite verifies core functionality throughout the application, including object creation,
application management, sorting, saving, and loading.
Developing these tests also strengthened my understanding of testing interactive applications and 
introduced me to techniques such as monkeypatching for simulating user input during automated tests.

# Challenges and Lessons Learned

The most challenging aspect of this project was designing its architecture before writing the implementation.
Initially, I found object-oriented programming difficult while studying Harvard's CS50P. 
Building this project provided an opportunity to apply OOP in a practical setting, significantly 
improving my understanding of classes, objects, and their interactions.
The project also introduced me to JSON-based data persistence, automated testing with "pytest", 
and user input validation. Working through these components helped me better understand how 
different parts of a software system work together to create a complete application.


# Future Improvements

Future versions of Application Tracker may include:
- Migration from JSON storage to SQLite
- A graphical user interface
- A web-based version
- AI-assisted verification of application deadlines and job links
- Interview scheduling and reminders
- Additional application analytics and reporting

These improvements would enhance scalability, usability, and automation 
while expanding the application's functionality.


# Technologies Used
- Python
- Object-Oriented Programming
- JSON
- pytest
- datetime
- validators

# Installation

### 1. Clone the repository:
```bash
git clone 
https://github.com/laurasarbah-wq/application-tracker.git
```
### 2. Navigate into the project directory:
```bash 
cd application-tracker
```

### 3. Install dependencies:
```bash
pip install -r requirements.txt
```

### 4. Running the Project
#### Run the application using:
```bash
python project.py
```

#### Run the test suite using:
```bash
pytest test_tracker.py
```
