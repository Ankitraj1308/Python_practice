class point:
    def __init__(self,x,y):
        self.x_cod = x
        self.y_cod = y

    def __str__(self):
        return "<{},{}>".format(self.x_cod,self.y_cod)

    def euclidean_Distance(self,other):
        return ((self.x_cod-other.x_cod)**2 + (self.y_cod-other.y_cod)**2)**0.5

    def origin_distance(self):
        # return (self.x_cod**2 + self.y_cod**2)**0.5
        return self.euclidean_Distance(point(0,0))

class line:
    def __init__(self,a,b,c):
        self.a = a
        self.b = b
        self.c = c

    def __str__(self):
        return "{}x + {}y + {}".format(self.a,self.b,self.c)

    def point_on_line(line,point):
        if line.a*point.x_cod + line.b*point.y_cod + line.c == 0:
            return "Point lies on the Line"
        else:
            return "Not on the Line"

    def shortest_path(line,point):
        return abs(line.a*point.x_cod + line.b*point.y_cod + line.c)/(line.a**2 + line.b**2)

class main:
    l = line(1,1,-2)
    y = point(1,10)
    print(l)
    print(y)
    print(l.point_on_line(y))
    print(l.shortest_path(y))