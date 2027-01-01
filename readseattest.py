import csv

with open("seats.csv") as file:
    reader = csv.DictReader(file)
    seats = []
    for row in reader:
        row["bjp_vs"] = float(row["bjp_vs"])
        row["india_parties"] = row["india_parties"].split(";")
        for party in row["india_parties"]:
            row[party] = float(row[party])
        seats.append(row)
print(seats[0])
