import requests
import json 

#fetch github user profile and save to file 
username = input("Enter a username: ")
response = requests.get(f"https://api.github.com/users/{username}" )
data = response.json()

#display profile info
try:
    print(data["name"])
    print(data["location"])
    print(data["public_repos"])
except KeyError:
    print("User not found")

#save only fields we care about 
profile = { "name": data["name"], "location": data["location"], "public_repos": data["public_repos"]}
with open(f"{username}_profile.json", "w") as file:
    json.dump(profile, file)



