mobilePlans = [

##### HIGH DATA PLAN #####

    {"name": "High Data Telstra",
     "company": "Telstra",
     "provider": "Telstra",
     "dataSize": 65,
     "price": 70.00},

    {"name": "High Data Optus",    
     "company": "Optus",
     "network": "Optus",
     "dataSize": 50,
     "price": 70.00},

    {"name": "High Data Vodafone",
     "company": "Vodafone",
     "provider": "Vodafone",
     "dataSize": 70,
     "price": 70.00},

##### LOW DATA PLAN #####

    {"name": "Low Data Telstra",
     "company": "Telstra",
     "provider": "Telstra",
     "dataSize": 30,
     "price": 25.00},

    {"name": "Low Data Optus",
     "company": "Optus",
     "network": "Optus",
     "dataSize": 20,
     "price": 30.00},

    {"name": "Low Data Vodafone",
     "company": "Vodafone",
     "provider": "Vodafone",
     "dataSize": 25,
     "price": 20.00}
]


for mobilePlan in mobilePlans:
    pricePerData = mobilePlan["price"] / mobilePlan["dataSize"]
    print(mobilePlan["name"], "has" ,mobilePlan["dataSize"], "GB of data and will cost $", mobilePlan["price"], ", this brings the Price-per-GB to $", pricePerData)