class Time:
    def __init__(self, hr, min, sec):
        self.hr = hr
        self.min = min
        self.sec = sec

    def getHr(self):
        return self.hr
    def setHr(self, nHr):
        self.hr = nHr

    def getMin(self):
        return self.min
    def setMin(self, nMin):
        self.min = nMin

    def getSec(self):
        return self.sec
    def setSec(self, nSec):
        self.sec = nSec

    def __str__(self):
        return f'{self.hr} : {self.min} : {self.sec}'

    def __add__ (self, other):
        tsec = self.sec + other.sec
        emin = tsec // 60
        tsec = tsec % 60
        tmin = self.min + other.min + emin
        ehr = tmin // 60
        tmin = tmin % 60
        thr = self.hr + other.hr + ehr
        return Time(thr, tmin, tsec)

t1 = Time(12, 33, 55)
t2 = Time(6, 30, 56)     
print(t1 + t2)     