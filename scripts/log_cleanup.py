import os
import time
from datetime import datetime

log_directory = "/opt/log-cleanup/test-logs"
report_folder= "/opt/log-cleanup/reports"

days_limit = 7
current_date = time.time()

os.makedirs(log_directory, exist_ok=True)
os.makedirs(report_folder, exist_ok=True)

deleted_files = []
kept_files = []

for file_name in os.listdir(log_directory):
    file_path = os.path.join(log_directory, file_name)

    if os.path.isfile(file_path) and file_name.endswith(".log"):
        modified_time = os.path.getmtime(file_path)
        file_age_days = (current_date - modified_time)/ 86400

        if file_age_days > days_limit:
            os.remove(file_path)
            deleted_files.append(file_name)
        else:
            kept_files.append(file_name)

report = f""" 
Log Cleanup Report
=========================================
Date                : {datetime.now()} 
cleanup limit       : Files older than {days_limit} days
Deleted Files       : {len(deleted_files)}
Remaining Log files : {len(kept_files)}
Deleted files names : 
"""
if deleted_files:
    for file_name in deleted_files:
        report += f"-{file_name}\n"
else:
    report += "No old log files found.\n"

report_path = os.path.join(report_folder,"cleanup_report.txt"
)

with open(report_path, "w") as file:
    file.write(report)

print(report)
print(f"Report saved at : {report_path}")