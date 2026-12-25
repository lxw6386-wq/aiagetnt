from injector import inject, Injector


class A:
    name: str = "llmops"


@inject
class B():
    def __init__(self, a: A):
        self.a = a

    def print(self):
        print(f"Name: {self.a.name}")


injector = Injector()
get = injector.get(B)
get.print()
