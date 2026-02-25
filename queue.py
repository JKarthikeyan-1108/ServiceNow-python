class Queue:
    def __init__(self,size):
        self.size=size
        self.queue=[None]*size
        self.rear=-1
        self.front=-1
    def is_empty(self):
        return self.rear==-1 or front>rear

    def is_full(self):
        return self.rear==(self.size-1)

    def enqueue(self,data):
        if self.front==self.rear==-1:
            self.front=self.rear=0
        self.queue[self.rear]=data
        self.rear+=1
q=Queue(5)
q.enqueue(10)
