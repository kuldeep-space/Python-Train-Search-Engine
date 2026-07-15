# Indian Railway Management System

A terminal-based Indian Railway Management System built with Python. This project demonstrates the fundamentals of Object-Oriented Programming (OOP), CSV file handling, REST API integration, and user authentication through a simple command-line interface.

## Features

* User registration
* User login
* Search trains between two stations
* Display train information
* CSV-based user data storage
* Object-Oriented Programming (OOP)
* Terminal-based interface

---

## Technologies Used

* Python 3
* Requests
* CSV
* REST API

---

## Project Structure

```text
Indian_Railway_basic/
│
├── main.py          # Entry point
├── login.py         # Login & Registration
├── Railways.py      # Railway API operations
├── user.csv         # User data
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/kuldeep-space/Indian_Railway_basic.git
```

Move into the project directory:

```bash
cd Indian_Railway_basic
```

Install dependencies:

```bash
pip install requests
```

Run the project:

```bash
python main.py
```

---

## Features Demonstrated

* Classes and Objects
* Encapsulation
* Constructors (`__init__`)
* CSV File Handling
* API Integration
* JSON Parsing
* Conditional Statements
* Loops
* Functions
* Modular Programming

---

## Sample Output

```text
=========================

   Welcome To Railways

=========================

Choose an option:

1. Login Existing User
2. Register New User
3. Exit

Choice: 2

Enter your Name: Kuldeep
Enter your Mobile Number: 9876543210
Enter your Email: kuldeep@example.com
Create Password: ********

Registered Successfully

Choose an option:

1. Login Existing User
2. Register New User
3. Exit

Choice: 1

Enter your Email: kuldeep@example.com
Enter your Password: ********

Kuldeep is successfully logged in >>

Enter Source Station Code: NDLS
Enter Destination Station Code: MMCT

Available Trains

--------------------------------------------------

Train No: 12952
Train Name: MMCT TEJAS RAJ
Starting Station: NDLS
Destination Station: MMCT

Train No: 12926
Train Name: PASCHIM EXPRESS
Starting Station: NDLS
Destination Station: MMCT

Enter Train Number: 12952

Journey Details

NDLS -- 0 km
        | 
        v
KOTA -- 458 km
        |
        v
VADODARA JN -- 950 km
        |
        v
MMCT -- 1391 km
```


---

## Project Goals

This project was created to practice:

* Python OOP
* Working with APIs
* Parsing JSON responses
* File handling using CSV
* Building modular terminal applications

---

## Acknowledgements

This project uses the **Indian Rail API** developed by the contributors of the following repository:

https://github.com/AniCrad/indian-rail-api

Special thanks to the maintainers of this project for making the API available. It was an excellent resource for learning and building this application.

---


## Author

Kuldeep

GitHub: https://github.com/kuldeep-space

---

## License

This project is intended for educational and learning purposes.
