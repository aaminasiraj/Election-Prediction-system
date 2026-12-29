chandni_chowk = { "seat": "Chandni Chowk", "bjp_vs": 52.9, "congress_vs": 29.7, "aap_vs": 14.7}
print(chandni_chowk)

indiablock_vs = chandni_chowk["congress_vs"] + chandni_chowk["aap_vs"]
print("The combined vote share of INDIA block is ", indiablock_vs, sep="")

if chandni_chowk["bjp_vs"] > indiablock_vs:
    print("bjp wins")
else:
    print("INDIA block wins")