# Disk Usage Monitoring Script

# import shutil
# import time
# def monitor_disk(interval=5):
#     while True:
#         total, used, free = shutil.disk_usage("/")
#         print(f"Usage: {used / total * 100:.2f}%  | Free: {free / (1024**3):.2f} GB")
#         time.sleep(interval)

# if __name__ == "__main__":
#     monitor_disk()



# import shutil
# import os
# import time

# # Threshold in percent
# ALERT_THRESHOLD = 80

# def check_disk_usage(interval=5):
#     # Get all mount points on Linux (common ones)
#     partitions = ["/", "/home", "/var", "/boot", "/tmp"]  # adjust as needed

#     while True:
#         print("\n--- Disk Usage ---")
#         for partition in partitions:
#             if os.path.exists(partition):
#                 total, used, free = shutil.disk_usage(partition)
#                 usage_percent = used / total * 100
#                 free_gb = free / (1024 ** 3)

#                 print(f"Partition {partition}: {usage_percent:.2f}% used | Free: {free_gb:.2f} GB")

#                 # Alert if usage > ALERT_THRESHOLD
#                 if usage_percent > ALERT_THRESHOLD:
#                     print(f"⚠️ ALERT! Partition {partition} usage above {ALERT_THRESHOLD}%!")

#         print("-" * 40)
#         time.sleep(interval)  # wait before next check

# if __name__ == "__main__":
#     check_disk_usage(interval=5)


# Log File Analyzer


# import re
# from collections import Counter

# def analyze_log(file_path):
#     log_levels = Counter()
#     error_messages = []
#     ip_addresses = Counter()

#     # Regex patterns
#     log_level_pattern = re.compile(r' - (INFO|WARNING|ERROR|DEBUG|CRITICAL) - ')
#     ip_pattern = re.compile(r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b')

#     with open(file_path, 'r') as file:
#         for line in file:
#             # Count log levels
#             level_match = log_level_pattern.search(line)
#             if level_match:
#                 log_levels[level_match.group(1)] += 1

#             # Collect error messages
#             if "ERROR" in line:
#                 error_messages.append(line.strip())

#             # Count IP addresses
#             ip_match = ip_pattern.search(line)
#             if ip_match:
#                 ip_addresses[ip_match.group()] += 1

#     print("\n--- Log Level Summary ---")
#     for level, count in log_levels.items():
#         print(f"{level}: {count}")

#     print("\n--- Error Messages ---")
#     for error in error_messages:
#         print(error)

#     print("\n--- Top IP Addresses ---")
#     for ip, count in ip_addresses.most_common(5):
#         print(f"{ip}: {count} times")

# # Example usage
# if __name__ == "__main__":
#     analyze_log("sample.log")

# ____Service Health Check
# Check if a service (nginx, docker) is running.

# import subprocess

# def check_service_systemctl(service_name):
#     try:
#         result = subprocess.run(
#             ["systemctl", "is-active", service_name],
#             capture_output=True,
#             text=True
#         )
#         return result.stdout.strip()
#     except FileNotFoundError:
#         return None
    
# def check_service_process(process_name):
#     try:
#         result = subprocess.run(
#             ["pgrep", "-f", process_name],
#             capture_output=True,
#             text=True
#         )
#         return  result.returncode == 0
#     except FileNotFoundError:
#         return False
    
# def check_service(service_name, process_name=None):
#     status = check_service_systemctl(service_name)
#     if status:
#         if status == "active":
#             return f"{service_name} is running (systemctl)."
#         else:
#             return f"{service_name} is NOT running(systemctl status: {status})."
#     else:
#         if process_name and check_service_process(process_name):
#             return f"{service_name} is running (process check)."
#         else:
#             return f"{service_name} is NOT running."
        
# if __name__ == "__main__":
#     print(check_service("nginx", "nginx"))
#     print(check_service("docker", "dockerd"))



# Take backup of a directory and compress it.


# Method 1: Using tarfile

# import tarfile
# import os
# from datetime import datetime

# def backup_directory(source_dir, output_dir):
#     os.makedirs(output_dir, exist_ok=True)
#     date_str = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
#     backup_filename = f"backup_{date_str}.tar.gz"
#     backup_path = os.path.join(output_dir, backup_filename)

#     with tarfile.open(backup_path, "w:gz") as tar:
#         tar.add(source_dir, arcname=os.path.basename(source_dir))
#     print(f"Backup created successfully: {backup_path}")

# source_directory = "/home/opstree/Python"
# backup_location = "/home/opstree/script"

# backup_directory(source_directory, backup_location)


# Method 2: Using zipfile

# import os
# import zipfile
# from datetime import datetime

# def backup_directory(source_dir, output_dir):
#     os.makedirs(output_dir, exist_ok=True)

#     date_str = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
#     zip_filename = f"backup_{date_str}.zip"
#     zip_path = os.path.join(output_dir, zip_filename)

#     with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
#         for root, dirs, files in os.walk(source_dir):
#             for file in files:
#                 full_path = os.path.join(root, file)
#                 relative_path = os.path.relpath(full_path, source_dir)
#                 zipf.write(full_path, relative_path)

#     print(f"Backup created successfully: {zip_path}")

# # Example usage
# source_directory = "/home/opstree/Python"
# backup_location = "/home/opstree/script"

# backup_directory(source_directory, backup_location)


# Project-5: Git Repository Auto Pull
# Automatically pull latest code from GitHub.

# import subprocess
# import os

# def pull_latest_code(repo_path, branch="master"):
#     try:
#         os.chdir(repo_path)
#         subprocess.run(["git", "fetch"], check=True)
#         subprocess.run(["git", "pull", "origin", branch], check=True)
#         print("Sucessfully pulled the Code.")
    
#     except subprocess.CalledProcessError as e:
#         print("An error occured")
#         print(e)
#     except FileNotFoundError:
#         print("Invalid repo")

# if __name__ == "__main__":
#     repo_directory = "/home/opstree/Python"  # Change this
#     branch_name = "master"  

#     pull_latest_code(repo_directory, branch_name)


#  cron job  in automaticall code--
# import subprocess
# import time

# def pull_latest_code(repo_path, branch="master"):
#     try:
#         subprocess.run(["git", "-C", repo_path, "fetch"], check=True)
#         subprocess.run(["git", "-C", repo_path, "pull", "origin", branch], check=True)
#         print("Successfully pulled the code.")

#     except subprocess.CalledProcessError as e:
#         print("An error occurred:")
#         print(e)

# if __name__ == "__main__":
#     repo_directory = "/home/opstree/Python"
#     branch_name = "master"
#     INTERVAL = 300  # 5 minutes

#     while True:
#         pull_latest_code(repo_directory, branch_name)
#         time.sleep(INTERVAL)


import subprocess
import os
from datetime import datetime

def push_code(repo_path, commit_message="Update code", branch="master"):
    
    try:
        os.chdir(repo_path)

        subprocess.run(["git", "add", "."], check=True)

        full_commit_message = f"{commit_message} - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        subprocess.run(["git", "commit", "-m", full_commit_message], check=True)

        
        subprocess.run(["git", "push", "origin", branch], check=True)

        print(f"Successfully pushed to {branch}.")

    except subprocess.CalledProcessError as e:
        print("An error occurred while pushing to the repository:")
        print(e)
    except FileNotFoundError:
        print("Invalid repository path.")

if __name__ == "__main__":
    repo_directory = "/home/opstree/Python"  # Replace with your path
    branch_name = "master"                        
    commit_message = "Auto-update code"        

    push_code(repo_directory, commit_message, branch_name)









