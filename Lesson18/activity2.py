s1=[1,2,3,4,5]
s2=[6,7,8,9,10]

s3=(list(zip(s1,s2)))

print(s3,"\n")

list1=['s', 't', 'r', 'i', 'n', 'g']
list2=['a', 'b', 'c', 'd', 'e', 'f']

for x,y in zip(list1, list2[::-1]):
    print(x,y)

countries= ['Argentina', 'Espainia', 'Cuba']
languages= ['Spanish', 'Spanish', 'español']

dict_new={countries: languages for countries,
          languages in zip(countries, languages)}
print('\n{}'.format(dict_new))

