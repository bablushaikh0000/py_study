# scenario: Processing log data
logs = [
    "2024-01-15,ERROR,Database connection failed",
    "2024-01-15,INFO,User logged in",
    "2024-01-16,ERROR,API timeout",
    "2024-01-16,WARNING,High memory usage",
]

# List comprehension: Extract all error messages
error_logs = [log for log in logs if "ERROR" in log]
print("Error Log: ", error_logs)

# Dict comprehension: Create log level count dictionary
log_levels = ["ERROR", "INFO", "WARNING"]
log_count = {lavel: sum(1 for log in logs if lavel in log) for lavel in log_levels}
print("Log Counts: ", log_count)

# Set comprehension: Get unique dates from logs
unique_dates = {log.split(",")[0] for log in logs}
print("Unique Dates: ", unique_dates)
