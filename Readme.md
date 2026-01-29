# Log Analysis with SQL Database

## Project Overview
A Python-based log analysis that parses system logs and stores them in an SQL database

## Project Evolution

### Phase 1: Log Counter
- Counted INFO, ERROR, and WARNING log levels
- Processed logs from a text file
- Displayed simple statistics

### Phase 2: SQL Database Integration
- Parse individual log entries (timestamp, level, message, user)
- Store logs in SQLite database
- Query data for advanced analytics
- Generate trend reports

---

## Technologies Used
- **Python 3.x**: Core programming language
- **SQLite3**: Lightweight SQL database (built into Python)
- **SQL**: Data querying and analysis

---

## Project Structure
```
log-analysis-sql/
│
├── README.md                          # This file
├── logs.txt                           # Sample log data
├── 01_log_counter.py                  # Original log counter (Phase 1)
├── 02_parse_logs_to_sql.py           # Parse and store logs in database
├── 03_query_logs.py                  # Query and analyze logs
└── logs.db                           # SQLite database (auto-generated)
```

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- No external packages required (uses built-in `sqlite3`)

### Setup Steps
1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/log-analysis-sql.git
   cd log-analysis-sql
   ```

2. Verify Python installation:
   ```bash
   python --version
   ```

3. Create the sample log file (`logs.txt`) with the provided sample data

---

## How to Use

### Step 1: Run the Log Counter
```bash
python 01_log_counter.py
```
This shows the counting approach.

### Step 2: Parse Logs into SQL Database
```bash
python 02_parse_logs_to_sql.py
```
This creates a database and inserts all parsed log entries.

### Step 3: Query and Analyze Logs
```bash
python 03_query_logs.py
```
This demonstrates various SQL queries for analysis.

---

## Database Schema

### Table: `logs`

| Column       | Type         | Description                          |
|-------------|--------------|--------------------------------------|
| id          | INTEGER      | Auto-incrementing primary key        |
| timestamp   | TEXT         | Log entry timestamp                  |
| level       | TEXT         | Log level (INFO, ERROR, WARNING)     |
| message     | TEXT         | Full log message                     |
| user        | TEXT         | Username extracted from log (if any) |
| created_at  | TIMESTAMP    | When record was inserted into DB     |

---

## SQL Queries Demonstrated

1. **Count logs by severity level**
   ```sql
   SELECT level, COUNT(*) as count FROM logs GROUP BY level;
   ```

2. **Find all errors in time range**
   ```sql
   SELECT * FROM logs WHERE level = 'ERROR' AND timestamp BETWEEN ? AND ?;
   ```

3. **Track user activity**
   ```sql
   SELECT user, COUNT(*) as actions FROM logs WHERE user IS NOT NULL GROUP BY user;
   ```

4. **Identify error trends over time**
   ```sql
   SELECT DATE(timestamp) as date, COUNT(*) as errors 
   FROM logs WHERE level = 'ERROR' GROUP BY DATE(timestamp);
   ```


## Sample Output

### From `02_parse_logs_to_sql.py`:
```
Database created: logs.db
Table 'logs' created successfully
Parsing logs from logs.txt...
Inserted: 2025-10-88 12:34:56 | INFO | User 'alice'
Inserted: 2025-10-88 12:35:01 | ERROR | No user
...
Successfully inserted 20 log entries into database
```

### From `03_query_logs.py`:
```
=== Log Statistics ===
INFO: 10
ERROR: 6
WARNING: 4

=== All ERROR Logs ===
ID: 2 | 2025-10-88 12:35:01 | ERROR | Failed to connect to database

=== User Activity ===
alice: 2 actions
bob: 2 actions
carol: 2 actions
...
```
## License
MIT License - Feel free to use this project for learning and portfolio purposes
