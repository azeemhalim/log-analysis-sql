# Log Level Counter
# This script counts INFO, ERROR, and WARNING in a log file

# Step 1: Create variables to count each log level
info_count = 0
error_count = 0
warning_count = 0

# Step 2: Open the log file and read it
file = open('logs.txt', 'r')

# Step 3: Read the file line by line
for line in file:
    # Step 4: Check if the line contains each log level
    if 'INFO' in line:
        info_count = info_count + 1
    
    if 'ERROR' in line:
        error_count = error_count + 1
    
    if 'WARNING' in line:
        warning_count = warning_count + 1

# Step 5: Close the file (important!)
file.close()

# Step 6: Print the results
print("=== Log Level Count ===")
print("INFO:", info_count, "✅")
print("ERROR:", error_count, "❌")
print("WARNING:", warning_count, "⚠️")
print("TOTAL:", info_count + error_count + warning_count)

if info_count > error_count and info_count > warning_count:
    print("Most common: INFO")
elif error_count > warning_count:
    print("Most common: ERROR")
else:
    print("Most common: WARNING")
