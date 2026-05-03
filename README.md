# Library Management System (CLI)

A Python application for managing book inventories and librarian access. It features a command-line interface for daily operations and a visualization module for analytical insights.

## Features
* **User Authentication:** Secure login system for library staff[cite: 8, 10].
* **Inventory Management:** Full CRUD (Create, Read, Update, Delete) support for book records[cite: 6, 8].
* **Advanced Search:** Filter books by ID or genre[cite: 6].
* **Analytics Dashboard:**
    * **Bar Charts:** Compare book ratings/points visually[cite: 8].
    * **Pie Charts:** Analyze the distribution of book genres[cite: 9].
    * **Statistics:** Automatic calculation of average book scores[cite: 8].

## Setup
1. Clone the repository.
2. Install requirements: `pip install -r requirements.txt`.
3. Run the application: `python src/main.py`.

## Data Format
The system uses flat-file storage (`.txt`) for portability, utilizing pipe-separated values (`|`) to store object attributes.