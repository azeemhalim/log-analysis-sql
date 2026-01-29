"""
03_query_logs.py
================
"""

import sqlite3

# ============================================
# Connect to Database
# ============================================
print("Connecting to logs.db...\n")
connection = sqlite3.connect('logs.db')
cursor = connection.cursor()


# ============================================
# QUERY 1: Overall Statistics
# ============================================
print("=" * 60)
print("QUERY 1: Overall Log Statistics")
print("=" * 60)
print("SQL: SELECT level, COUNT(*) FROM logs GROUP BY level;\n")

cursor.execute("""
    SELECT level, COUNT(*) as count 
    FROM logs 
    GROUP BY level 
    ORDER BY count DESC
""")

print("Log Level Statistics:")
print("-" * 30)
for row in cursor.fetchall():
    level, count = row
    emoji = "✅" if level == "INFO" else "❌" if level == "ERROR" else "⚠️"
    print(f"  {level:10} {count:3} {emoji}")

print()


# ============================================
# QUERY 2: All ERROR Logs (Critical for Troubleshooting)
# ============================================
print("=" * 60)
print("QUERY 2: All ERROR Logs (For Troubleshooting)")
print("=" * 60)
print("SQL: SELECT * FROM logs WHERE level = 'ERROR';\n")

cursor.execute("""
    SELECT id, timestamp, level, message 
    FROM logs 
    WHERE level = 'ERROR'
    ORDER BY timestamp
""")

print("All ERROR entries:")
print("-" * 60)
errors = cursor.fetchall()
for error in errors:
    log_id, timestamp, level, message = error
    print(f"  ID {log_id:2} | {timestamp} | {message}")

print(f"\nTotal ERRORS found: {len(errors)} ❌")
print()


# ============================================
# QUERY 3: User Activity Tracking
# ============================================
print("=" * 60)
print("QUERY 3: User Activity Tracking")
print("=" * 60)
print("SQL: SELECT user, COUNT(*) FROM logs WHERE user IS NOT NULL")
print("     GROUP BY user ORDER BY count DESC;\n")

cursor.execute("""
    SELECT user, COUNT(*) as action_count 
    FROM logs 
    WHERE user IS NOT NULL 
    GROUP BY user 
    ORDER BY action_count DESC
""")

print("User Activity Summary:")
print("-" * 30)
user_activities = cursor.fetchall()
for user, count in user_activities:
    print(f"  {user:10} {count} actions")

print(f"\nTotal active users: {len(user_activities)}")
print()


# ============================================
# QUERY 4: WARNING Logs (Potential Issues)
# ============================================
print("=" * 60)
print("QUERY 4: All WARNING Logs (Potential Issues)")
print("=" * 60)
print("SQL: SELECT * FROM logs WHERE level = 'WARNING';\n")

cursor.execute("""
    SELECT timestamp, message 
    FROM logs 
    WHERE level = 'WARNING'
    ORDER BY timestamp
""")

print("WARNING entries to investigate:")
print("-" * 60)
warnings = cursor.fetchall()
for timestamp, message in warnings:
    print(f"  {timestamp} | {message}")

print(f"\nTotal WARNINGS: {len(warnings)} ⚠️")
print()


# ============================================
# QUERY 5: Recent Activity (Last 10 Entries)
# ============================================
print("=" * 60)
print("QUERY 5: Most Recent Log Entries")
print("=" * 60)
print("SQL: SELECT * FROM logs ORDER BY id DESC LIMIT 10;\n")

cursor.execute("""
    SELECT id, timestamp, level, message 
    FROM logs 
    ORDER BY id DESC 
    LIMIT 10
""")

print("Last 10 log entries:")
print("-" * 60)
for log_id, timestamp, level, message in cursor.fetchall():
    emoji = "✅" if level == "INFO" else "❌" if level == "ERROR" else "⚠️"
    print(f"  {emoji} [{level:7}] {timestamp} | {message[:40]}...")

print()


# ============================================
# QUERY 6: Specific User Activity
# ============================================
print("=" * 60)
print("QUERY 6: Specific User Activity (Example: 'alice')")
print("=" * 60)
print("SQL: SELECT * FROM logs WHERE user = 'alice';\n")

cursor.execute("""
    SELECT timestamp, level, message 
    FROM logs 
    WHERE user = 'alice'
    ORDER BY timestamp
""")

print("All activity for user 'alice':")
print("-" * 60)
alice_logs = cursor.fetchall()
for timestamp, level, message in alice_logs:
    print(f"  {timestamp} | [{level:7}] {message}")

print(f"\nTotal actions by alice: {len(alice_logs)}")
print()


# ============================================
# QUERY 7: Error Rate Analysis
# ============================================
print("=" * 60)
print("QUERY 7: Error Rate Analysis")
print("=" * 60)
print("Calculating percentage of ERROR logs vs total logs...\n")

# Get total count
cursor.execute("SELECT COUNT(*) FROM logs")
total_logs = cursor.fetchone()[0]

# Get error count
cursor.execute("SELECT COUNT(*) FROM logs WHERE level = 'ERROR'")
error_count = cursor.fetchone()[0]

# Calculate percentage
error_rate = (error_count / total_logs * 100) if total_logs > 0 else 0

print(f"Total Logs:    {total_logs}")
print(f"Total Errors:  {error_count}")
print(f"Error Rate:    {error_rate:.1f}%")

if error_rate > 25:
    print("⚠️  HIGH ERROR RATE - System needs attention!")
elif error_rate > 10:
    print("⚠️  Moderate error rate - Monitor closely")
else:
    print("✅ Error rate is acceptable")

print()


# ============================================
# QUERY 8: Find Logs with Specific Keywords
# ============================================
print("=" * 60)
print("QUERY 8: Search for Specific Issues (Keyword: 'disk')")
print("=" * 60)
print("SQL: SELECT * FROM logs WHERE message LIKE '%disk%';\n")

cursor.execute("""
    SELECT timestamp, level, message 
    FROM logs 
    WHERE message LIKE '%disk%' 
    ORDER BY timestamp
""")

print("Logs related to 'disk':")
print("-" * 60)
disk_logs = cursor.fetchall()
for timestamp, level, message in disk_logs:
    emoji = "❌" if level == "ERROR" else "⚠️"
    print(f"  {emoji} {timestamp} | {message}")

print(f"\nFound {len(disk_logs)} disk-related log entries")
print()


# ============================================
# Summary Report
# ============================================
print("=" * 60)
print("SUMMARY REPORT")
print("=" * 60)

cursor.execute("SELECT COUNT(*) FROM logs")
total = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM logs WHERE level = 'INFO'")
info = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM logs WHERE level = 'ERROR'")
errors = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM logs WHERE level = 'WARNING'")
warnings = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(DISTINCT user) FROM logs WHERE user IS NOT NULL")
unique_users = cursor.fetchone()[0]

print(f"Total Log Entries:     {total}")
print(f"INFO Logs:             {info} ({info/total*100:.1f}%)")
print(f"ERROR Logs:            {errors} ({errors/total*100:.1f}%)")
print(f"WARNING Logs:          {warnings} ({warnings/total*100:.1f}%)")
print(f"Unique Active Users:   {unique_users}")
print()

# System Health Assessment
print("System Health Assessment:")
if errors > warnings:
    print("  ❌ CRITICAL - More errors than warnings. Immediate action required!")
elif errors > total * 0.2:
    print("  ⚠️  WARNING - Error rate is concerning. Investigation recommended.")
else:
    print("  ✅ HEALTHY - System operating within normal parameters.")

print()
print("=" * 60)


# ============================================
# Close Connection
# ============================================
connection.close()
print("\n✅ Database connection closed")

