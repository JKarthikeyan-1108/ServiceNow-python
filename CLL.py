class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class CLL:
    def __init__(self):
        self.head =None

    def insert_at_begin(self,data):
        temp=self.head
        node =Node(data)
        if not temp:
            self.head =node
            node.next=node
            return
        last = temp
        while last.next !=temp:
            last =last.next

        node.next=self.head
        self.head =node
        last.next =node


##    def display(self):
##        temp =self.head
##        while temp.next!=self.head:
##            print(temp.data)
##            temp=temp.next
##        print(temp.data)

obj =CLL()
obj.insert_at_begin(10)
obj.insert_at_begin(20)
obj.display()
        
