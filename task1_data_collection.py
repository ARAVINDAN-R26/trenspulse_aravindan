import requests
import time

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
    "entertainment": [],
    "others": []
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
for id in data[:100]:
    story_url = f"https://hacker-news.firebaseio.com/v0/item/{id}.json"
    story = fetch_data_from_url(story_url)

    for category in categories.keys():  #for getting the keys in the category
        for keyword in categories[category]: # for getting all the keywords in each category
            if keyword.lower() in story["title"].lower().split(): #split for comparing with words not matching characters
               # print(f"category: {category}, key: {keyword}, title: {story["title"]}")
                grouped[category].append(story) #storing the stories under specific categories
                # print(grouped[category])
                break
    time.sleep(2) # to reduce the amount of api request



