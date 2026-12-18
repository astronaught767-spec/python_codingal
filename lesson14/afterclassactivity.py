def range_sqrt(nn,nh):
    squares=[]
    even=[]
    odd=[]
                

    for num in range(nn,nh+1):
        sq=num**2
        squares.append(sq)


        if sq%2==0:
            even.append(sq)
        else:
            odd.append(sq)

    print("Squares:", squares)
    print("Even squares:", even)
    print("Odd squares:", odd)

    nn=int(input("Enter the starting number of the range: "))
    nh=int(input("Enter the ending number of the range: "))

    range_sqrt(nn,nh)
