dict1 = {'id1': {'student_name': 'sanjith', 'class': 'C', 'subjects': 'maths, english, science'}, 'id2': {'student_name': 'Geethik', 'class': 'C', 'subjects': 'maths, english, science'}, 'id3': {'student_name': 'sanjith', 'class': 'C', 'subjects': 'maths, english, science'}, 'id4': {'student_name': 'Rian', 'class': 'C', 'subjects': 'maths, english, science'}}
result = {}
seen_list = []
for studentinf, details in dict1.items:
    unique_list = {details('student_name'), details('class'), details('subjects')}