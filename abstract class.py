from abc import ABC,abstractmethod
class ABsclass(ABC):
    def print (self,x):
        print("passeed value x")
    @abstractmethod
    def task(self):
        print("we are inside of the Absclass")
class test_class(ABsclass):
    def task(self):
        print("we are inside of the test class")
test_obj=test_class()
test_obj.task()
test_obj.print(180)