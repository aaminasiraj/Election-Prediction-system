import csv

def load_seats(filename):
    with open(filename) as file:
        reader = csv.DictReader(file)
        seats = []
        for row in reader:
            row["bjp_vs"] = float(row["bjp_vs"])
            row["india_parties"] = row["india_parties"].split(";")
            for party in row["india_parties"]:
                row[party] = float(row[party])
            seats.append(row)
        return seats

seats = load_seats("seats.csv")

def india_share(seat):
    total = 0
    for party in seat["india_parties"]:
        total = total + seat[party]
    return round(total, 2)

def winner(seat):
    if abs(seat["bjp_vs"] - india_share(seat)) <= 2:
        return "TOSS-UP"
    if seat["bjp_vs"] > india_share(seat):
        return "BJP"
    else:
        return "INDIA"

def is_correct(seat,result):
    return result == seat["winner24"]
    
countbjp = 0
countindia = 0
countwins = 0
counttoss = 0
for seat in seats:
    result = winner(seat)
    if result == "BJP":
        print("BJP wins in", seat["seat_name"])
        countbjp = countbjp + 1
    elif result == "INDIA":
        print("INDIA wins in", seat["seat_name"])
        countindia = countindia + 1
    elif result == "TOSS-UP":
        print("TOSS-UP situation for the seat",seat["seat_name"])
        counttoss = counttoss + 1
    if is_correct(seat, result):
        countwins = countwins + 1
    
print("BJP:", countbjp, "\n"+"INDIA:" ,countindia, "\nTOSS-UP:", counttoss )
print("correct:", countwins, "out of", len(seats) - counttoss )
