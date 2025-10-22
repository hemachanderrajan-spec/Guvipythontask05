#To filter out people under 18
people = [{"name": "vidhya" , "age": 36},
          {"name":"krish", "age":10},
          {"name": "papu", "age":17},
          {"name":"hem", "age":40}]
child = list(filter(lambda x:x["age"]<=18 ,people))
print("child:", child)
adults_names = list(map(lambda x:x["name"],filter(lambda x:x["age"]>=18 ,people)))
print("Adults_names:", adults_names)





