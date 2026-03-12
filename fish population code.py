# Fish Population Monitoring Project
# Area: Arabian Sea Coast

import pandas as pd

# Create dataset
data = {
    "Date": [
        "2026-01-10","2026-01-10","2026-02-05","2026-02-05",
        "2026-03-12","2026-03-12","2026-04-08","2026-04-08",
        "2026-05-14","2026-05-14"
    ],
    
    "Location": [
        "Arabian Sea Coast","Arabian Sea Coast","Arabian Sea Coast",
        "Arabian Sea Coast","Arabian Sea Coast","Arabian Sea Coast",
        "Arabian Sea Coast","Arabian Sea Coast","Arabian Sea Coast",
        "Arabian Sea Coast"
    ],
    
    "Species": [
        "Oil Sardine","Indian Mackerel","Anchovy","Tuna",
        "Seer Fish","Sardine","Mackerel","Catfish","Shark","Ray Fish"
    ],
    
    "Fish_Count": [230,180,140,70,60,210,170,95,18,30],
    
    "Depth_m": [15,20,18,40,35,15,22,25,50,45],
    
    "Water_Temp_C": [27,27,26,26,28,28,29,29,30,30],
    
    "Salinity_PSU": [35,35,34,34,35,35,36,36,36,36]
}

# Convert to DataFrame
df = pd.DataFrame(data)

print("Fish Population Monitoring Data\n")
print(df)

# Total fish population
total_fish = df["Fish_Count"].sum()

print("\nTotal Fish Observed:", total_fish)

# Species wise population
print("\nSpecies Wise Fish Population\n")
species_population = df.groupby("Species")["Fish_Count"].sum()

print(species_population)