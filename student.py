class StudentClass:
    def __init__(self):
        self.studentsmarks={}
        self.Name=""
    
    def __str__(self):
        return f"stored data = {self.Name},{self.studentsmarks}"

    def inputValues(self,Name,**marks):
        self.Name=Name
        self.studentsmarks=marks

    def avg(self):
        Sum=0
        totalSubjects=0
        for i in self.studentsmarks.values():
            Sum+=i
            totalSubjects+=1
        average=Sum/totalSubjects
        return average

    def calculate_percentage(self):
        all_result = list(self.studentsmarks.values())
        total = sum(all_result)
        length = len(all_result) * 100
        percentage = (total / length) * 100
        return percentage

st1=StudentClass()
st1.inputValues("uttam",C=90,Maths=32,Python=87)
st2=StudentClass()
st2.inputValues("ramnd",C=55,Maths=89,Python=23)
st3=StudentClass()
st3.inputValues("peter",C=23,Maths=11,Python=100)
st1.avg()
print(st1.calculate_percentage())