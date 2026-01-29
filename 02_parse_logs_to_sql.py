"""
02_parse_logs_to_sql.py
=======================
This script:
1. Creating a SQLite database and table
2. Parsing log entries from text file
3. Extracting structured data (timestamp, level, message, user)
4. Inserting parsed data into SQL database

This is Phase 2 of the log analysis project - moving from temporary
counting to permanent storage in a database.
"""

import sqlite3
import re
from datetime import datetime

# ============================================
# STEP 1: Create Database Connection
# ============================================
print("Creating database connection...")

# Connect to SQLite database (creates file if doesn't exist)
connection = sqlite3.connect('logs.db')
cursor = connection.cursor()

print("✅ Database created: logs.db")


# ============================================
# STEP 2: Create Table Schema
# ============================================
print("\nCreating table schema...")

# SQL command to create logs table
create_table_sql = """
CREATE TABLE IF NOT EXISTS logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT NOT NULL,
    level TEXT NOT NULL,
    message TEXT NOT NULL,
    user TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
"""

cursor.execute(create_table_sql)
connection.commit()

print("✅ Table 'logs' created successfully")
print("\nTable Schema:")
print("  - id: Auto-incrementing primary key")
print("  - timestamp: When the log event occurred")
print("  - level: INFO, ERROR, or WARNING")
print("  - message: Full log message")
print("  - user: Username (if found in log)")
print("  - created_at: When record was inserted to database")


# ============================================
# STEP 3: Define Function to Parse Log Lines
# ============================================

def parse_log_line(line):
    """
    Parse a single log line and extract structured data
    
    Input format: "2025-10-88 12:34:56 INFO User 'alice' logged in"
    
    Returns: dictionary with timestamp, level, message, user
    """
    # Remove extra whitespace
    line = line.strip()
    
    # Split the line into parts
    parts = line.split(' ', 3)  # Split into max 4 parts
    
    if len(parts) < 4:
        return None  # Invalid log line
    
    timestamp = parts[0] + ' ' + parts[1]  # "2025-10-88 12:34:56"
    level = parts[2]                        # "INFO", "ERROR", "WARNING"
    message = parts[3]                      # Rest of the message
    
    # Try to extract username from message using regex
    # Looks for pattern: User 'username'
    user_match = re.search(r"User '(\w+)'", message)
    user = user_match.group(1) if user_match else None
    
    return {
        'timestamp': timestamp,
        'level': level,
        'message': message,
        'user': user
    }


# ============================================
# STEP 4: Read and Parse Log File
# ============================================
print("\n" + "="*50)
print("Parsing logs from logs.txt...")
print("="*50)

# Open and read the log file
with open('logs.txt', 'r') as file:
    log_lines = file.readlines()

# Counter for successfully inserted records
inserted_count = 0

# Process each log line
for line in log_lines:
    # Parse the log line
    log_data = parse_log_line(line)
    
    if log_data:
        # SQL INSERT statement
        insert_sql = """
        INSERT INTO logs (timestamp, level, message, user)
        VALUES (?, ?, ?, ?)
        """
        
        # Execute INSERT with parsed data
        cursor.execute(insert_sql, (
            log_data['timestamp'],
            log_data['level'],
            log_data['message'],
            log_data['user']
        ))
        
        # Show what was inserted
        user_info = f"User '{log_data['user']}'" if log_data['user'] else "No user"
        print(f"✅ Inserted: {log_data['timestamp']} | {log_data['level']} | {user_info}")
        
        inserted_count += 1

# Commit all inserts to database
connection.commit()

print("="*50)
print(f"✅ Successfully inserted {inserted_count} log entries into database")
print("="*50)


# ============================================
# STEP 5: Verify Data Was Inserted
# ============================================
print("\n" + "="*50)
print("Verification: Counting records in database...")
print("="*50)

# Query to count total records
cursor.execute("SELECT COUNT(*) FROM logs")
total_records = cursor.fetchone()[0]
print(f"Total records in database: {total_records}")

# Query to count by log level
cursor.execute("""
    SELECT level, COUNT(*) as count 
    FROM logs 
    GROUP BY level 
    ORDER BY count DESC
""")

print("\nBreakdown by log level:")
for row in cursor.fetchall():
    level, count = row
    emoji = "✅" if level == "INFO" else "❌" if level == "ERROR" else "⚠️"
    print(f"  {level}: {count} {emoji}")


# ============================================
# STEP 6: Close Database Connection
# ============================================
connection.close()
print("\n✅ Database connection closed")
