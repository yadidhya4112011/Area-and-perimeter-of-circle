#create class 
class circle:
    def __init__(self,radius):
        radius = float(input("Enter the radius of the circle: "))
        self.radius = radius
        perimeter = 2 * 3.14 * radius
        print("The perimeter of the circle is: ", perimeter)

    def __init__(self, area):
        radius = float(input("Enter the radius of the circle: "))
        self.area = area
        area = 3.14 * radius ** 2
        print("The area of the circle is: ", area)

# create object of the class
circle1 = circle(0)
circle2 = circle(0)        
