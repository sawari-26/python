'''
import json
food_ratings = {"organic dog food": 2, "human food": 10}
json.dumps(food_ratings)
print(food_ratings)



import json
person={
    "name": "sawari",
    "isTall": True,
    "hobbies": ["reading", "travelling"],
    "age": 20,
    "address": {
        "city": "mumbai",
    "state": "maharashtra"
    },
    "friends": [
        {
            "name": "siddhi",
            "hobbies": ["coding", "painting"]
        },
        {
            "name": "sneha",
            "hobbies": ["dancing", "singing"]
        }
    ]
}

with open("hello_person.json", mode="w", encoding="utf-8")as write_file:
    json.dump(person, write_file)
'''
import json
json_var = """
{
    "country" : {
        "name" : "India",
        "Language_spoken": [
            {
                "name": ["Hindi", "English", "Marathi"]
            }
        ]
    
     }

}
"""
var = json.loads(json_var)
print(var)