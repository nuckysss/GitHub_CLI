GitHub CLI Activity Viewer
This is a simple Python command-line tool that fetches and displays a GitHub user’s recent public activities using the GitHub REST API.
It also caches responses locally to improve performance and allow offline access.

Features
Fetches user events from the GitHub API
Displays activity type, repository, timestamp, and commit messages (if available)
Saves fetched data to a local cache (cache.json)
Falls back to cached data if the API returns nothing


No external libraries are required — only Python’s standard library is used:
os
sys
json
urllib.request

How to Use
Clone or download the project.
Open a terminal in the project directory.
Run the script with a GitHub username:
python github.py <username>

Example:
python github.py theboy

This will:
Fetch the 30 most recent public events for the user octocat(this also depends on the number of events that the user has)
Print them in a human-readable format
Save them into cache.json

Cache System
Every run appends new activity data to cache.json
If the API returns nothing, the program will try to read from cache.json instead
This makes it possible to view previously fetched data offline

Example Output
Created At: [2025-09-12T18:23:45Z]
Activity Type: PushEvent
Repo Name: octocat/Hello-World
  Commit: Fix typo in README

----------------------------------------
Created At: [2025-09-12T16:10:01Z]
Activity Type: CreateEvent
Repo Name: octocat/Test-Repo

Written for practice with APIs, JSON, and File I/O in Python.
https://roadmap.sh/projects/github-user-activity
