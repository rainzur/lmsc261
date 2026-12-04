import json

data_json = open("alien.json") #not a dict
data_dict = json.load(data_json) # is dict
print(data_dict)

keys = data_dict.keys() # returns list
for k in keys:
    print(k)

values = data_dict.values()
for v in values:
    print(v)

both = data_dict.items()
for k, v in both:
    print(k, v)