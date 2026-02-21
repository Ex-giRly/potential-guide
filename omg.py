numbers1 = [2, 4, 5, 6, 9]
numbers2 = [4, 5, 8, 8, 9]

result = map(lambda x,y: x + y, numbers1, numbers2)

print("Addition of the lists")

print(list(result))

dav = [1, 2, 3, 4, 5, 6, 7]

def sq(n):
    return n*n
square = list(map(sq, dav))

print(dav)

print("Square of numbers in list")
print(square)