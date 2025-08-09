import turtle as T

T.Screen().bgcolor("red")
T.screensize(1000,1000)
T.title("Spiral")

size = 0

while True:
    for i in range(4):
        T.fd(size +1)
        T.left(90)
        size-=5
    size+=1