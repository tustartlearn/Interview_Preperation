# 3-MySQL Practice Setup

MySQL CLI is not currently installed on this machine, so this folder includes a zero-setup local SQL runner powered by Python's built-in `sqlite3`.

## Quick Start (Run SQL Right Here)

1. Open `practice.sql` and write or edit your SQL queries.
2. Open the integrated terminal in this folder (`d:\Interview Preperation\3-MySQL`) and run:

```powershell
python run_sql.py
```

To run a different `.sql` file:

```powershell
python run_sql.py my_queries.sql
```

## Using Full MySQL Later (Optional)

If you want to practice MySQL-specific syntax (like `AUTO_INCREMENT`, `ENUM`, `SHOW DATABASES`, or stored procedures):

1. Install **MySQL Community Server** (or XAMPP/Docker).
2. Either run from the terminal:
   ```powershell
   mysql -u root -p < practice.sql
   ```
3. Or install the **SQLTools** + **SQLTools MySQL/MariaDB** extensions in the Extensions panel (`Ctrl+Shift+X`) to run queries directly from the editor with `Ctrl+E Ctrl+E`.
