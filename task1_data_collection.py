import requests

url = "https://hacker-news.firebaseio.com/v0/topstories.json"  # storing the url of topstories in a variable

try:
    response = requests.get(url) # doing a get request in the specified url and storing the response
    if response.status_code == 200: # check whether the response is successful
        print(response.json()) 
    else:
        print("Request failed")       
except:
    print("Request failed")


