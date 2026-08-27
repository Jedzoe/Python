# tuple = organized and immutable ()
# list  = organized and mutable []
# set = unique, unorganized, and mutable {} uses .add
# dictionary = unique, organized, and mutable

# mutable = can be change
# immutable = cannot be change
# organized = in order
# unorganized = not in order

student_info = {
      #keys    #values, both #items
    "name": "Sepayla",
    "age": 19,
    "address": "Ward 1, Minglanilla, Cebu"
}

student_info["color"] = "blue"
print(student_info)

student_info["age"] = 20
print(student_info)

student_info["address"] = "Ward 1, Minglanilla, Cebu"
print(student_info)

del student_info["color"]
print(student_info)

for info, value in student_info.items():
    print(f"{info}: {value}")

