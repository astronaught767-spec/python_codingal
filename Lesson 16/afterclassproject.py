dict={'Codingal':3,'is':2,'best':2,'for':2,'Coding':1}


print(dict)

ta=int(input("Enter a value: "))

fr=0

for  value in dict.value():
    if value==ta:
        fr+=1

print("Frequency of", ta, "is", fr)