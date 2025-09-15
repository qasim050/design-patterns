from abc import ABC, abstractmethod
import copy
class person(ABC):
    def __init__(self,name):
        self._name = name
    @abstractmethod
    def clone(self):
        pass
    @abstractmethod
    def display(self):
        pass
    def set_name(self,name):
        self._name = name
    def get_name(self):
        return self._name
    
class teacher(person):
    def __init__(self, name,course):
        super().__init__(name)
        self._course = course
    def clone(self):
        print("tezcher have been clone")
        return copy.deepcopy(self)
    @property
    def display(self):
        print (f"teacher name is: {self._name} how teache: {self._course}")
    def set_course(self,course):
        self._course = course
    def get_course(self):
        return self._course
class student(person):
    def __init__(self, name,teacher:teacher):
        super().__init__(name)
        self._teacher = teacher
    def clone(self):
        print("student have been clone")
        return copy.deepcopy(self)
    @property
    def display(self):
        print(f"student name is {self._name} the teacher is: {self._teacher._name} his course is: {self._teacher._course}")
tea = teacher("ali","oop")
teachercloe = tea.clone()
teachercloe.display
stu = student("gasim",teachercloe)
studentclone = stu.clone()
studentclone.display
teachercloe.set_course("data")
teachercloe.display
studentclone.display