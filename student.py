from random import randint

"""

student.py

Dani - Fall, 2022

"""

class Student:

    def __inut__(self, name = "", numScores = 0):

        self._name = name
        self._numScores = numScores

        self._scores = []
        for _ in range(numScores):
            self._scores.append(0)

    def setScore(self, index, score):
        self._scores[index] = score

    def avgScore(self):
        """ Calculate and return the average score """

    def __str__(self):
        """ Return a string representation of an object """

        theStr = ""
        theStr = "Name " + self._name +"\n"

        for i in range(self._numScores):
            theStr += "Score " + str(i + 1)
            theStr += ": " + str(self.scores[i]) + "\n"

        return theStr

# Test driver below

def main(numScores = 3):

    # Create the list and put 5 students into it
    students = list()
    names = ("Juan","Bill","Stacy","Maria","Charley")

    for name in names:
        s = Student(name)
        for index in range(numScores):
            s.setScore(index, randint(70, 100))
        students.append(s)

    # Print the contents
    print("The List of students:")
    for s in students:
        print(s)

if __name__ == "__main__":
    main()
