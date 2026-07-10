import os
import shutil
import re
import requests

# Fixed webpage
url = "https://example.com"

# Send request to webpage
response = requests.get(url)

# Extract title using Regular Expression
match = re.search(r"<title>(.*?)</title>", response.text, re.IGNORECASE | re.DOTALL)

if match:
    title = match.group(1).strip()
else:
    title = "Title not found"

# Save title to a text file
filename = "webpage_title.txt"

with open(filename, "w") as file:
    file.write("Website Title:\n")
    file.write(title)

print("Title saved successfully.")

# Create backup folder if it doesn't exist
backup_folder = "backup"

if not os.path.exists(backup_folder):
    os.mkdir(backup_folder)

# Copy file to backup folder
shutil.copy(filename, backup_folder)

print("Backup created successfully.")