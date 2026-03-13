class student:
    def __init__(self, grade):
        self.__grade = grade
    def grade(self):
        return self.__grade
    def sgrade(self, grade):
        if 1 <= grade <= 10:
            self.__grade = grade
        else:
            print("invalid grade")
s = student(8)
print(s.grade())
s.sgrade(10)
print(s.grade())