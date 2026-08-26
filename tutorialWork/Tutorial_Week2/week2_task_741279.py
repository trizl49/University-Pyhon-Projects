data = int(input("Enter data amount (whole numbers): "))
carrier = input("Enter preffered carrier (optus or telstra): ")

# prices
telstraLow = "15"
telstraMed = "25"
telstraHigh = "50"

optusLow = "10"
optusMed = "30"
optusHigh = "45"

# telstra calc
if data <=10 and carrier == "telstra":
    print("The low data plan for Telstra is $",telstraLow)
elif data >10 and data <25 and carrier == "telstra":
    print("The medium data plan for Telstra is $",telstraMed)
elif data >=25 and carrier == "telstra":
    print ("The high data plan for Telstra is $",telstraHigh)

# optus calc
elif data <=10 and carrier == "optus":
    print("The low data plan for Optus is $",optusLow)
elif data >10 and data <25 and carrier == "optus":
    print("The medium data plan for Optus is $",optusMed)
elif data >=25 and carrier == "optus":
    print ("The high data plan for Optus is $",optusHigh)

# fallback
else:
    print("The data you have entered is incorrect try again")
