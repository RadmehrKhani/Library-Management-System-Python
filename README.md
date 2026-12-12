# Library Management System

A Python-based Library Management System built using Object-Oriented Programming (OOP), JSON data persistence, and modular architecture.

## Overview

This project is a command-line application designed to manage a library's books and members. It allows users to add books, register members, borrow and return books, and store data persistently using JSON files.

## Features

- Add and manage books
- Register library members
- Prevent duplicate ISBNs and member IDs
- Borrow and return books
- Track borrowed books for each member
- Display available and borrowed books
- Validate user input and handle errors
- Save and load data using JSON files
- Detect inconsistent borrowing records

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- JSON
- Exception Handling
- Git and GitHub

## Project Structure

```text
Library-Management-System-Python/
│
├── main.py
├── book.py
├── member.py
├── library.py
├── books.json
├── members.json
└── .gitignore
```

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/RadmehrKhani/Library-Management-System-Python.git
```

2. Navigate to the project directory:

```bash
cd Library-Management-System-Python
```

3. Run the application:

```bash
python main.py
```

## Data Storage

The application uses two JSON files:

- `books.json`: Stores book information and availability status.
- `members.json`: Stores member information and borrowed books.

Data is saved automatically, allowing information to persist between application sessions.

## Future Improvements

- Add a graphical user interface (GUI)
- Implement a database such as SQLite
- Add book search and filtering
- Improve reporting and statistics

## Author

**Radmehr Khani**

[GitHub Profile](https://github.com/RadmehrKhani)
