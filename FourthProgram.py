# info = {
#     "name": "Hardik",
#     "subject": ["Python", "C", "Java"],
#     "age": "18",
#     "22": "13",
# }

# print(info)
# print(info["name"])
# info["name"] = "Krishnammm"
# info["surname"] = "hAHAHAHA"
# print(info)

# null_dict = {}
# null_dict["name"] = "Broskiiiii"
# print(null_dict)

# student = {
#     "name": "Hardik",
#     "subjects" : {
#         "Physics": "77",
#         "Chemistry": "88",
#         "Mathematics" : "99",

#     }
# }
# print(student)
# print(student["subjects"]["Mathematics"])
# print(student.keys())
# print(list(student.keys()))
# print(len(student))
# print(student.values())
# print(list(student.values()))
# print(student.items())
# pairs = list(student.items())
# print(pairs[0])


# print(student.get("name"))
# # Correct way to print 

# # student.update({"city" : "Kolkata"})
# student.update({"name" : "cat sam"})
# print(student)

# SETS
collection = {1, 2, 3, 4, "hello", "hello", 9}
print(collection)
print(len(collection))
collection2 = set()
collection2.add(1)
collection2.add("hohoho")
collection2.add((1,2,3))
collection2.add(2)
# collection.add([1,2,3]) we cannot add lists nd others in set only unmutable can be added not mutable
collection2.remove(1)
# collection.clear()
print(type(collection2))
print(collection2.pop())
print(collection2)

print(collection.union(collection2))
print(collection.intersection(collection2))
