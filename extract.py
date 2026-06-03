import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("AUTH_TOKEN")

BASE_URL = "https://api.github.com/repos/home-assistant/core"

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Accept": "application/vnd.github+json"
}


# FUNCTION TO EXTRACT THE PULL REQUEST DATA 
def fetch_pull_requests():

    url = BASE_URL + "/pulls?state=closed"
    response = requests.get(url, headers = headers)
    pull_requests = response.json()
    return pull_requests


# FUNCTION TO EXTRACT THE CODE REVIEW DATA
def fetch_reviews(pr_number):

    url = f"{BASE_URL}/pulls/{pr_number}/reviews"
    response = requests.get(url, headers = headers)
    reviews = response.json()
    return reviews


# FUNCTION TO FETCH THE CODE CHECK STATUS DATA
def fetch_statuses(statuses_url):

    response = requests.get(statuses_url, headers=headers)
    statuses = response.json()
    return statuses