seats = [
    {"seat_name": "Chandni Chowk", "bjp_vs": 52.94, "congress_vs": 29.67, "aap_vs": 14.74, "bsp_vs": 0.92, "others_vs": 1.73},
    {"seat_name": "North East Delhi", "bjp_vs": 53.90, "congress_vs": 28.85, "aap_vs": 13.06, "bsp_vs": 2.59, "others_vs": 1.60},
    {"seat_name": "East Delhi", "bjp_vs": 55.35, "congress_vs": 24.24, "aap_vs": 17.44, "bsp_vs": 1.52, "others_vs": 1.45},
    {"seat_name": "New Delhi", "bjp_vs": 54.77, "congress_vs": 26.91, "aap_vs": 16.33, "bsp_vs": 0, "others_vs": 1.99},
    {"seat_name": "North West Delhi", "bjp_vs": 60.49, "congress_vs": 16.88, "aap_vs": 21.01, "bsp_vs": 0, "others_vs": 1.62},
    {"seat_name": "West Delhi", "bjp_vs": 60.05, "congress_vs": 19.92, "aap_vs": 17.47, "bsp_vs": 0.92, "others_vs": 1.64},
    {"seat_name": "South Delhi", "bjp_vs": 56.58, "congress_vs": 13.56, "aap_vs": 26.35, "bsp_vs": 1.22, "others_vs": 2.29},
]

countbjp = 0
countindia = 0
for seat in seats:
    indiablock_vs = round(seat["congress_vs"] + seat["aap_vs"], 2)
    print("vote share of INDIA block is ", indiablock_vs, sep="")

    if seat["bjp_vs"] > indiablock_vs:
        print("bjp wins in the seat of ", seat["seat_name"], sep="")
        countbjp = countbjp +1
    else:
        print("INDIA block wins in the seat of", seat["seat_name"])
        countindia = countindia + 1


print("BJP:", countbjp, "\n"+"INDIA:" ,countindia )