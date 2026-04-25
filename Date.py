class Date:
    def __init__(self,a,b,c):
        self.d=a
        self.m=b
        self.y=c
    def day (self):
        print("Day=",self.d)
    def month(self):
        print("month=",self.m)
    def year(self):
        print("year=",self.y)
    def monthname(self):
        month=["jan","feb","march","april","may","june","july","aug","sep","oct","nov","dec"]
        print("monthname:",month[self.m])
    def isleapyear(self):
        if((self.y % 400==0) and (self.y % 100==0)):
            print("the is a leap year")
        elif((self.y % 4==0) and (self.y % 100!=0)):
            print("the is  a leap year")
        else:
            print("the is  not a leap year")
d1=Date(3,8,2008)
d1.day()
d1.month()
d1.year()
d1.monthname()
d1.isleapyear()