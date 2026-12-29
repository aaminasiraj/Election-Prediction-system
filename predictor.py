seats = [
    {"seat_name": "Chandni Chowk", "bjp_vs": 52.94, "congress_vs": 29.67, "aap_vs": 14.74, "bsp_vs": 0.92, "others_vs": 1.73, "winner24": "BJP"},
    {"seat_name": "North East Delhi", "bjp_vs": 53.90, "congress_vs": 28.85, "aap_vs": 13.06, "bsp_vs": 2.59, "others_vs": 1.60, "winner24": "BJP"},
    {"seat_name": "East Delhi", "bjp_vs": 55.35, "congress_vs": 24.24, "aap_vs": 17.44, "bsp_vs": 1.52, "others_vs": 1.45, "winner24": "BJP"},
    {"seat_name": "New Delhi", "bjp_vs": 54.77, "congress_vs": 26.91, "aap_vs": 16.33, "bsp_vs": 0, "others_vs": 1.99, "winner24": "BJP"},
    {"seat_name": "North West Delhi", "bjp_vs": 60.49, "congress_vs": 16.88, "aap_vs": 21.01, "bsp_vs": 0, "others_vs": 1.62, "winner24": "BJP"},
    {"seat_name": "West Delhi", "bjp_vs": 60.05, "congress_vs": 19.92, "aap_vs": 17.47, "bsp_vs": 0.92, "others_vs": 1.64, "winner24": "BJP"},
    {"seat_name": "South Delhi", "bjp_vs": 56.58, "congress_vs": 13.56, "aap_vs": 26.35, "bsp_vs": 1.22, "others_vs": 2.29, "winner24": "BJP"},
]

def india_share(seat):
    indiablock_vs = round(seat["congress_vs"] + seat["aap_vs"], 2)
    return indiablock_vs

def winner(seat):
    if seat["bjp_vs"] > india_share(seat):
        return "BJP"
    else:
        return "INDIA"

def is_correct(seat,result):
    return result == seat["winner24"]
    
countbjp = 0
countindia = 0
countwins = 0
for seat in seats:
    result = winner(seat)
    if result == "BJP":
        print("BJP wins in", seat["seat_name"])
        countbjp = countbjp + 1
    elif result == "INDIA":
        print("INDIA wins in", seat["seat_name"])
        countindia = countindia + 1
    if is_correct(seat, result):
        countwins = countwins + 1
    
print("BJP:", countbjp, "\n"+"INDIA:" ,countindia )
print("correct:", countwins, "out of", len(seats) )