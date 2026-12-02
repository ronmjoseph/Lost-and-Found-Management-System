# Lost & Found Management System

A desktop application built with Python, Tkinter, and MySQL to keep track of lost and found items, developed as a Semester 1 group project for **Algorithmic Thinking with Python (UCEST105)**.

It uses Tkinter (`ttk`) for the user interface and a local MySQL database to store entries, search through reported items, and update their status once resolved.

## What it does
- Log a lost or found item along with where it was seen and who to contact
- Search existing records by item name or location
- Select a row from the table to mark it as `Resolved` or delete it

## Built with
- Python 3
- Tkinter (`ttk`)
- MySQL & `pymysql`

## Files in this repository
- `main.py` - GUI layout and database operations
- `database.sql` - SQL commands to set up the database and `items` table
- `config_example.py` - Sample config file for storing your MySQL password locally

## How to run it

1. Clone the repository:
   ```bash
   git clone https://github.com/ronmjoseph/Lost-and-Found-Management-System.git
   cd Lost-and-Found-Management-System
   ```

2. Install the MySQL connector:
   ```bash
   pip install pymysql
   ```

3. Set up the database:
   Open your MySQL client and run the queries inside `database.sql` to create the `lost_found` database and `items` table.

4. Add your MySQL password:
   Rename `config_example.py` to `config.py` (or create a new `config.py` file) and put your local MySQL password in it:
   ```python
   MYSQL_PASSWORD = "your_password"
   ```
   (`config.py` is listed in `.gitignore` so your password stays on your machine.)

5. Run the app:
   ```bash
   python main.py
   ```

## Team Members
- Ron Mathew Joseph ([@ronmjoseph](https://github.com/ronmjoseph))
- Ravi Sankar RK ([@ravisankarrk](https://github.com/ravisankarrk))
- Abel M Santhosh ([@abelmsanthosh](https://github.com/abelmsanthosh))