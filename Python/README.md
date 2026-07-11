# Python File Handling and JSON Practice

This repository contains simple Python examples for working with text files, JSON data, and dictionary-based data storage. It is a beginner-friendly project that can later be expanded into a FastAPI-based application.

## Project Purpose

The main goal of this project is to demonstrate basic Python concepts such as:

- Reading and writing text files
- Using file pointers and file modes
- Converting Python data into JSON format
- Loading JSON data from a file
- Working with sample employee data

These examples are useful as a foundation for building APIs, especially when you want to move from simple scripts to a FastAPI service later.

## What This Project Contains

### 1. file.py
This script demonstrates basic file handling in Python.

It performs the following actions:
- Opens the file named file.txt in read/write mode
- Reads the file content
- Moves the file pointer to the beginning using seek(0)
- Reads the first line and all lines
- Appends a new line to the file
- Reads the updated content again

This file is useful for understanding how Python handles text files and how file pointers work.

### 2. json_code.py
This script shows how to work with JSON data in Python.

It includes:
- A list of dictionaries containing sample employee information
- Writing the dictionary data to a text file using json.dump()
- Reading the JSON file employee.json using json.load()
- Printing the loaded data and its type

This is a good example of how Python objects can be stored in JSON format and later retrieved.

### 3. employee.json
This file stores sample employee data in JSON format.

Example content:
- Name
- Phone number
- Address

It is used as input data for the JSON examples in the project.

### 4. dict.txt
This file contains the output of the dictionary data written by json_code.py.

It shows how Python list/dictionary data is stored as structured JSON text.

### 5. file.txt
This is the text file used by file.py.

It acts as a sample file for practicing file reading and writing operations.

## How to Run the Project

Make sure you are in the project folder and run the scripts using Python.

### Run the file handling example
```bash
python file.py
```

### Run the JSON example
```bash
python json_code.py
```

## Requirements

This project uses only Python built-in features, so you only need:

- Python 3.x
- No extra libraries are required for the current version

## Notes

This repository is currently a basic Python practice project. It does not yet contain a full FastAPI application.

However, it can be used as a starting point to build a FastAPI project with features such as:

- Creating an endpoint to return employee data
- Adding a POST endpoint to insert new employees
- Saving data to JSON files through API requests
- Building a small REST API for file-based data storage

## Future FastAPI Expansion Ideas

If you want to turn this project into a FastAPI application, you can extend it by adding:

- A GET endpoint to read employee data
- A POST endpoint to add new employee records
- A PUT endpoint to update employee information
- A DELETE endpoint to remove employee records
- JSON file persistence for real data storage

## Summary

This project teaches the basics of:

- File handling in Python
- JSON serialization and deserialization
- Working with dictionaries and lists
- Reading and writing data from files

It is a simple but useful starting point for learning Python and later moving into FastAPI development.
