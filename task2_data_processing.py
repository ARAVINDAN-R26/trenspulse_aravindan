import json
from datetime import datetime

data = {}
with open("grouped_stories.json", "r") as f:
    data = json.load(f)

updated_fields = {
    "technology": [],
    "worldnews": [],
    "sports": [],
    "science": [],
    "entertainment": []
}

for category, story in data.items(): # fetching both category and the values of each category which is a list of dict
    for s in story[:25]: # to get only 25 stories in each category

        #creating a dictionary with the new updated keys and getting the required values
        # then appending the new dictionary to the same category of updated field 
        updated_fields[category].append({"post_id": s["id"],
                                         "title": s["title"],
                                         "category": category,
                                         "score": s["score"],
                                         "num_comments": s["descendants"],
                                         "author": s["by"],
                                         "collected_at": datetime.now().strftime("%y-%m-%d  %H:%M:%S")                                     
                                         })

# print(json.dumps(updated_fields, indent=2))
# for category in updated_fields.keys(): # to print the len of the data in each category
#     print(len(updated_fields[category]))