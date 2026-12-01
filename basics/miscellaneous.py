class fraction:
    def __init__(self,x,y):
        self.num = x
        self.den = y

    def __str__(self):
        return '{}/{}'.format(self.num,self.den)

    def __add__(self,other):
        new_num = self.num*other.den + self.den*other.num
        new_den = self.den*other.den

        return '{}/{}'.format(new_num,new_den)

class main:
    x = fraction(3,4)
    y = fraction(1,2)
    print(x+y)