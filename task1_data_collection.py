import requests
import time
import json

url = "https://hacker-news.firebaseio.com/v0/topstories.json"  # storing the url of topstories in a variable
headers = {"User-Agent": "TrendPulse/1.0"}

categories = {"technology": ["AI", "software", "tech", "code", "computer", "data", "cloud", "API", "GPU", "LLM"],
              "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
              "sports": ["NFL", "NBA", "FIFA", "sport", "game", "team", "player", "league", "championship"],
              "science": ["research", "study", "space", "physics", "biology", "discovery", "NASA", "genome"],
              "entertainment": ["movie", "film", "music", "Netflix", "game", "book", "show", "award", "streaming"]
              }

grouped = {
    "technology": [],
    "worldnews": [],
    "sports": [],
    "science": [],
    "entertainment": []
}

def fetch_data_from_url(url):
    try:
        response = requests.get(url, headers=headers) # doing request to get top story id's 
        if response.status_code == 200: # check if the connection is successful
            data = response.json() #converting the output into an json string
            return data   
    except Exception as e:
        print("An error occurred:", e)

data = fetch_data_from_url(url)
 
for category, keywords in categories.items(): #category.items to get both key and value
    # To search for story on the specific category
    for id in data[:500]: #data[:500] to get 500 data id's 
        story_url = f"https://hacker-news.firebaseio.com/v0/item/{id}.json"
        story = fetch_data_from_url(story_url)
        
        #check is story is none or title is not present in returned story
        # if none is returned or title key is not present skip that story
        if not story or "title" not in story: 
            continue

        #check for every story if it is matching with the current category 
        # keywords have value specific to current category   
        for keyword in keywords:
            if keyword.lower() in story["title"].lower().split():
                grouped[category].append(story) #storing the story into the grouped dictionary
                break
    
    time.sleep(2)  # once per category, 5 times total

#saving the grouped value into a file for data cleaning process
with open("grouped_stories.json", "w") as f:
    json.dump(grouped, f, indent=2)
print("write completed")