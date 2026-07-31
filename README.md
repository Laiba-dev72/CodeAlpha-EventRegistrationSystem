# Event Registration System

## Project Description

This is a web-based Event Registration System developed using Flask and SQLite. It allows users to register for events by providing their details. The system stores registration information permanently in the database and allows users to view registered participants.

This project was developed as part of the CodeAlpha Internship Program.

## Features

- Register participants for events
- Store participant details permanently using SQLite database
- View registered participants through the view page
- Display registration success message
- Simple and user-friendly interface
- Data remains saved after restarting the server

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS

## Project Structure

text
Event Registration System
│
├── app.py
├── database.db
│
├── templates
│   ├── index.html
│   ├── success.html
│   └── view.html
│
└── static
    └── style.css

How to Run

Install Flask

pip install flask

Run the Application

python app.py

Open your browser:

http://127.0.0.1:5000

Working Flow

1. User opens the registration page.
2. User enters event details.
3. Flask processes the submitted data.
4. Data is stored in SQLite database.
5. Registration success message is displayed.
6. Registered participants can be viewed.


Author

Laiba Muqadas

