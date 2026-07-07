# Q3. Create two lists: countries and capitals. 
# Use zip() to print each country with its capital.

print("Countries and Their Capitals:\n")

countries = ["Pakistan", "Japan", "China", "Korea", "Philippines"]

capitals = ["Islamabad", "Tokyo", "Beijing", "Seoul", "Manila"]

for country, capital in zip(countries, capitals):
    print(f"Country: {country} | Capital: {capital}")
