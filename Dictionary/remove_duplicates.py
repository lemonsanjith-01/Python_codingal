dict1 = {'id1': {'student_name': 'sanjith', 'class': 'C', 'subjects': 'maths, english, science'}, 'id2': {'student_name': 'Geethik', 'class': 'C', 'subjects': 'maths, english, science'}, 'id3': {'student_name': 'sanjith', 'class': 'C', 'subjects': 'maths, english, science'}, 'id4': {'student_name': 'Rian', 'class': 'C', 'subjects': 'maths, english, science'}}
result = {}
seen_list = []
for student_id, details in dict1.items():
    unique_key = (details["student_name"], details["class"], details["subjects"])
    if unique_key not in seen_list:
        seen_list.append(unique_key)
        result[student_id] = details
dict1 = result
print(dict1)