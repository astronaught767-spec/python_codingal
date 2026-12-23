test_dict={
    "gt":1,
    "rcb":9,
    "mi":9,
    "csk":2}

print(test_dict)

b=9

res=0

for key in test_dict:
    if test_dict[key]==b:
        res+=1
print(res)

