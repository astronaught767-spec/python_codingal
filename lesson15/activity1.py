student_id={'id1':{'name':'gt','class':'ipl','subject_integration':'winning'},'id2':{'name':'rcb','class':'ipl','subject_integration':'losing'},'id3':{'name':'mi','class':'ipl','subject_integration':'cheating'},'id4':{'name':'csk','class':'ipl','subject_integration':'Thala for a reason'},'id5':{'name':'kkr','class':'ipl','subject_integration':'show-off'}}



result = {}
list=[]

for student_id,details in student_id.items():
    unique_key=(details['name'],details['class'],details['subject_integration'])


    if unique_key not in list:
        list.append(unique_key)
        result[student_id] = details


for k,v in result.items():
    print(f"{k}: {v}")
