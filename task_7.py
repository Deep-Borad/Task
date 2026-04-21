# Task 7: Flatten Nested JSON
# Input Dataset
# {
#  "user": {
#    "id": 1,
#    "profile": {
#      "name": "John",
#      "address": {
#        "city": "NY"
#      }
#    }
#  }
# }

# Requirements
# Flatten keys using dot notation

def flatten_json(y):
    out = {}

    def flatten(x, name=''):
        if type(x) is dict:
            for a in x:
                flatten(x[a], name + a + '.')
        else:
            out[name[:-1]] = x

    flatten(y)
    return out

data = { "user": { "id": 1, "profile": { "name": "John", "address": { "city": "NY" } } } }
print(flatten_json(data))
