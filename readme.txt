# Peak-Powerhouse

## Project Description

Peak Powerhouse is a gym database management system built with MySQL and Python. It stores information about gym locations, employees, members, memberships, products, and sales.

The Python application allows users to view records from all tables and add, update, or delete records in the sales_details table.

## Authors
Arthur Adjamoglian  
Min Deng  

CS340 - Group 3

## Project Files

- `peak_powerhouse_ddl.sql` - Creates the database tables and loads sample data.
- `peak_ph_db_queries.sql` - Contains the SQL queries.
- `peak_powerhouse_plsql.sql` - Stored procedures for insert, update, delete, and reset.
- `python_crud.py` - Contains the Python database class.
- `run_python_crud.py` - Tests the database operations.
- `CLI_OUT.txt` - Shows the test results.
- `python_quick_install_modules.py` - Installs modules and virtual environment
- `python_quick_install_ddl.py` - Loads database
- `requirements.txt` - Modules needed for install
- `peak_powerhouse_intall.ps1` - Powershell file for faster installation
- `peak_powerhouse_intall.sh` - Bash file for faster installation

## The Super Fast Installation Instructions
1 - Rename `example.env` to `.env`.

2 - Open the .env file and check the host, username, and password. Update them to match your local MySQL settings.

The default settings are:
- Host: localhost
- Username: root
- Password: (empty)

3 - Open terminal in project folder, then run peak_powerhouse_install using the following command:

For Windows:

    .\peak_powerhouse_install.ps1

For MacOS:

    ./peak_powerhouse_install.sh

Note this shell script will create a virtual environment, activate the environment, install modules,
load ddl and stored procedures to database, and even run the command line application for you!
If you need to run the application again after initial installation use the command below.
*ATTENTION* This quick install contains a mysql command line dependency!

## Run the Application

Run the following command in terminal:

    python peak_cli.py

## Quick Installation Instructions
1 - Rename `example.env` to `.env`.

2 - Open the .env file and check the host, username, and password. Update them to match your local MySQL settings.

The default settings are:
- Host: localhost
- Username: root
- Password: (empty)

3 - Open terminal in project folder, then run python_quick_install_modules.py using the following command:

For Windows:

    python python_quick_install_modules.py

For MacOS:

    python3 python_quick_install_modules.py

This will set up virtual environment, and install modules.

4 - Activate virtual environment:

For Windows:

    .venv\Scripts\Activate.ps1

For MacOS:

    source .venv/bin/activate

5 - Run python_quick_install_ddl.py using the following command:

For Windows:

    python python_quick_install_ddl.py

For MacOS:

    python3 python_quick_install_ddl.py

This will load the database.


## Run the Application

Run the following command in terminal:

    python peak_cli.py


## Step-by-Step Installation Instructions

1 - Rename `example.env` to `.env`.

2 - Open the .env file and check the host, username, and password. Update them to match your local MySQL settings.

The default settings are:
- Host: localhost
- Username: root
- Password: (empty)

3 - Set up virtual environment, run the following code below in terminal. 
*Make sure you are in the project folder*:

For Windows:

    python -m venv .venv
    .venv\Scripts\Activate.ps1

For MacOS:

    python3 -m venv .venv
    source .venv/bin/activate

4 - Run this script using pip to install required modules:

    pip install -r requirements.txt

## Database Setup
5 - Create a MySQL database named peak_ph_db

6 - Import peak_powerhouse_ddl.sql into the database using MySQL Workbench

7 - The database should include sample data for testing


## Run the Application

Run the following command in terminal:

    python peak_cli.py


## Expected Output

The program prints data from all 8 tables.

It also shows the results of adding, updating, and deleting a record in the sales_details table.

The test output is included in CLI_OUT.txt.



## Acknowledgements

- Some code was based on the starter code from the CS340 Python CRUD Query App Assignment.

- The database design and project code were created by Arthur Adjamoglian and Min Deng.

- No AI was used in this assignment. All work is original.

