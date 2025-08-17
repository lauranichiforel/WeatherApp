from abc import ABC, abstractmethod

class Observer(ABC):
    def __init__(self):
        self.subject = None

    @abstractmethod
    def update(self):
        pass
