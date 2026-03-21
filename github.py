import os
import sys
import json
import urllib.request

#get username from command line
try:
    username = sys.argv[1]
except ValueError:
    print("User not found. Check the username and try again.")

if len(sys.argv) < 2:
    sys.exit("Usage: python github.py <username>")

#fetch data from GitHub
pull_user_request = f"https://api.github.com/users/{username}/events"

headers = {
    "User-Agent": "MyGitHubCLI"
    }
req = urllib.request.Request(pull_user_request, headers= headers)
try:
    response = urllib.request.urlopen(req)
    data = response.read()
except Exception as e:
    sys.exit(f"Error fetching data: {e}")

#parse json from github api
activities =[]
activities = json.loads(data)

#create and cache data to file to improve perfomance
with open("cache.json", "w") as file:
    json.dump(activities, file, indent=4)

#read from file
if not os.path.exists("cache.json"):
    pass
try:
    with open("cache.json", "r") as file:
        cached_events = json.load(file)
        if not isinstance(cached_events, list):
            cached_events = []
except (json.JSONDecodeError, FileNotFoundError):
    cached_events = []

#loop and display activities
#Read thru github apidocs to know how they named their fields
for activity in activities:
    activity_type = activity.get("type", "Unknown event")
    repo_name = activity.get("repo", {}).get("name", "No repo found")
    created_at = activity.get("created_at", "Unknown time")

    if activity_type == "PushEvent":
        commits = activity.get("payload", {}).get("commits", [])
        for commit in commits:
            message = commit.get("message", "No commit message")
            print(f"Created At: [{created_at}]")
            print(f"Activity Type: {activity_type}")
            print(f"Repo Name: {repo_name}")
            print(f"Message: {message}")
    else:
        print(f"Created At: [{created_at}]")
        print(f"Activity type: {activity_type}")
        print(f"Repo Name: {repo_name}") 
