seats = [
    {"seat_name": "Chandni Chowk", "bjp_vs": 52.94, "congress_vs": 29.67, "aap_vs": 14.74, "india_parties": ["congress_vs", "aap_vs"], "winner24": "BJP"},
    {"seat_name": "North East Delhi", "bjp_vs": 53.90, "congress_vs": 28.85, "aap_vs": 13.06, "india_parties": ["congress_vs", "aap_vs"], "winner24": "BJP"},
    {"seat_name": "East Delhi", "bjp_vs": 55.35, "congress_vs": 24.24, "aap_vs": 17.44, "india_parties": ["congress_vs", "aap_vs"], "winner24": "BJP"},
    {"seat_name": "New Delhi", "bjp_vs": 54.77, "congress_vs": 26.91, "aap_vs": 16.33, "india_parties": ["congress_vs", "aap_vs"], "winner24": "BJP"},
    {"seat_name": "North West Delhi", "bjp_vs": 60.49, "congress_vs": 16.88, "aap_vs": 21.01, "india_parties": ["congress_vs", "aap_vs"], "winner24": "BJP"},
    {"seat_name": "West Delhi", "bjp_vs": 60.05, "congress_vs": 19.92, "aap_vs": 17.47, "india_parties": ["congress_vs", "aap_vs"], "winner24": "BJP"},
    {"seat_name": "South Delhi", "bjp_vs": 56.58, "congress_vs": 13.56, "aap_vs": 26.35, "india_parties": ["congress_vs", "aap_vs"], "winner24": "BJP"},
    {"seat_name": "Allahabad", "bjp_vs": 56.1, "sp_vs": 35.2, "congress_vs": 3.59, "india_parties": ["sp_vs", "congress_vs"], "winner24": "INDIA"},
    {"seat_name": "Amethi", "bjp_vs": 49.9, "congress_vs": 44.0, "india_parties": ["congress_vs"], "winner24": "INDIA"},
    {"seat_name": "Azamgarh", "bjp_vs": 35.4, "sp_vs": 60.8, "india_parties": ["sp_vs"], "winner24": "INDIA"},
    {"seat_name": "Badaun", "bjp_vs": 47.7, "sp_vs": 46.0, "congress_vs": 4.8, "india_parties": ["sp_vs", "congress_vs"], "winner24": "INDIA"},
    {"seat_name": "Bahraich", "bjp_vs": 53.9, "sp_vs": 40.7, "congress_vs": 3.48, "india_parties": ["sp_vs", "congress_vs"], "winner24": "BJP"},
    {"seat_name": "Ballia", "bjp_vs": 47.9, "sp_vs": 46.3, "india_parties": ["sp_vs"], "winner24": "INDIA"},
    {"seat_name": "Banda", "bjp_vs": 47.1, "sp_vs": 41.3, "congress_vs": 7.29, "india_parties": ["sp_vs", "congress_vs"], "winner24": "INDIA"},
    {"seat_name": "Barabanki", "bjp_vs": 46.7, "sp_vs": 37.1, "congress_vs": 13.82, "india_parties": ["sp_vs", "congress_vs"], "winner24": "INDIA"},
    {"seat_name": "Bareilly", "bjp_vs": 53.1, "sp_vs": 37.4, "congress_vs": 6.95, "india_parties": ["sp_vs", "congress_vs"], "winner24": "BJP"},
    {"seat_name": "Chandauli", "bjp_vs": 47.6, "sp_vs": 46.3, "india_parties": ["sp_vs"], "winner24": "INDIA"},
]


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
