uno=[1,2,3,4,5]
dos=[6,7,8,9,10]

resulto=map(lambda x, y: x + y, uno, dos)
print(list(resulto))

numbros=[1,2,3,4,5]

def sq(n):
    return n * n
square=list(map(sq, numbros))
print("Squares of numbers in the list")
print(square)
