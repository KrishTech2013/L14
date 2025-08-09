import turtle as Polygon

Polygon.Screen().bgcolor("Red")
Polygon.pencolor("Green")
Polygon.screensize(500,400)

Number_Of_Sides = int(input("Enter the number of sides of the polygon: "))
Length_Of_Side = int(input("Enter the length of the side: "))

Angle = 360/Number_Of_Sides

for i in range(Number_Of_Sides):
    Polygon.forward(Length_Of_Side)
    Polygon.right(Angle)
Polygon.done()