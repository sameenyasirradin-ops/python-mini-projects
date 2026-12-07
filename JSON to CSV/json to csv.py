import json
import csv

with open("employees.json") as file:
    data = json.load(file)

headers = data[0].keys()

with open("employees.csv", "w", newline="") as csv_file:
    writer = csv.DictWriter(csv_file, fieldnames=headers)
    writer.writeheader()
    
    for person in data:
        if person["salary"]>45000:
            writer.writerow(person)
    