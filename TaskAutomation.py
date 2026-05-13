import os
import shutil
import re
import requests
from bs4 import BeautifulSoup

print("TASK AUTOMATION USING PYTHON")
print("1. Move JPG Files")
print("2. Extract Email Addresses")
print("3. Scrape Webpage Title")

choice = int(input("Enter your choice: "))

if choice == 1:
    source_folder = input("Enter source folder path: ")
    destination_folder = input("Enter destination folder path: ")

    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)

    files = os.listdir(source_folder)

    for file in files:
        if file.endswith(".jpg"):
            source_path = os.path.join(source_folder, file)
            destination_path = os.path.join(destination_folder, file)

            shutil.move(source_path, destination_path)

            print(f"{file} moved successfully")

    print("All JPG files moved.")

elif choice == 2:
    file = open("input.txt", "r")
    data = file.read()
    file.close()

    emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", data)

    output = open("emails.txt", "w")

    for email in emails:
        output.write(email + "\n")

    output.close()

    print("Email addresses extracted successfully.")

elif choice == 3:
    url = input("Enter webpage URL: ")

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.title.text

    file = open("webpage_title.txt", "w")

    file.write("Webpage Title: " + title)

    file.close()

    print("Webpage title saved successfully.")
    print("Title:", title)

else:
    print("Invalid Choice")
