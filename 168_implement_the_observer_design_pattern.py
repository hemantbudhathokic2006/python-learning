# Question 168: Implement the Observer design pattern.

class Channel:
    def __init__(self):
        self.subscribers = []

    def publish(self, title):
        for notify in self.subscribers:
            notify(title)

ch = Channel()
ch.subscribers.append(lambda t: print("New video:", t))
ch.publish("Python Basics")
