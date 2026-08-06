machines = [
    {"ID":"M101","Plant":"PlantA","Hours":1000,"Downtime":50,"Energy":5000,"Units":10000,"Maintenance":2000},
    {"ID":"M102","Plant":"PlantA","Hours":900,"Downtime":80,"Energy":4500,"Units":8500,"Maintenance":2500},
    {"ID":"M103","Plant":"PlantB","Hours":1100,"Downtime":40,"Energy":5500,"Units":12000,"Maintenance":1800},
    {"ID":"M104","Plant":"PlantB","Hours":950,"Downtime":100,"Energy":4800,"Units":9000,"Maintenance":3000}
]

# Calculate Efficiency and Production Cost
for m in machines:
    m["Efficiency"] = m["Units"] / (m["Hours"] - m["Downtime"])
    m["CostPerUnit"] = m["Maintenance"] / m["Units"]

print("Machine Details")
for m in machines:
    print(m)

# Inefficient Machines
print("\nInefficient Machines")
for m in machines:
    if m["Efficiency"] < 10:
        print(m)

# Highest Maintenance Cost
print("\nHighest Maintenance Cost")
print(max(machines, key=lambda x: x["Maintenance"]))

# Plant-wise Efficiency
plant = {}
count = {}

for m in machines:
    plant[m["Plant"]] = plant.get(m["Plant"], 0) + m["Efficiency"]
    count[m["Plant"]] = count.get(m["Plant"], 0) + 1

print("\nPlant Wise Efficiency")
for p in plant:
    print(p, plant[p] / count[p])

# Preventive Maintenance
print("\nMachines Requiring Preventive Maintenance")
for m in machines:
    if m["Maintenance"] > 2000:
        print(m)

# Sort by Efficiency
machines.sort(key=lambda x: x["Efficiency"], reverse=True)

print("\nSorted by Efficiency")
for m in machines:
    print(m)

# Save Report
file = open("maintenance.txt", "w")
for m in machines:
    file.write(str(m) + "\n")
file.close()

# Read Report
print("\nMaintenance Report")
file = open("maintenance.txt", "r")
print(file.read())
file.close()