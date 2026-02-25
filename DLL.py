class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
        self.prev=None

class DLL:
    def __init__(self):
        self.head=None
        self.tail=None

    def add_at_begin(self,data):
        node=Node(data)
        temp =self.head
        if temp:
            temp.prev =node
            node.next=temp
            self.head=node
        else:
            self.head=node
            self.tail=node

    def add_at_last(self,data):
           node=Node(data)
           temp =self.tail
           if temp:
               temp.next =node
               node.prev=temp
               self.tail=node
           else:
               self.add_at_first(data)

    def __getitem__(self,pos):
        if pos>=0:
            temp=self.head
            count=0
            while temp:
                if count ==pos:
                    return temp
                count+=1
                temp=temp.next
            return "pos doesn't exists"
        else:
            temp=self.tail
            count=-1
            while temp:
                if count ==pos:
                    return temp
                count-=1
                temp =temp.prev
            return "pos doesn't exists"

    def add_in_between(self,data,pos):
        node=Node(data)
        temp=self[pos]
        if not temp:
            return "pos doesn't exist"
        elif temp == self.head:
            self.add_at_first(data)
        elif temp == self.tail:
            self.add_at_last(data)
        else:
            temp2=temp.prev
            temp.prev=node
            temp2.next=node
            node.prev=temp2
            node.next=temp
#Magic Method  
    def __str__(self):
        temp=self.head
        l=""
        while temp:
            l+= f"{temp.data} <-> "
            temp=temp.next
        return "None <->" + l +" None"

    def BDisplay(self):
        temp =self.tail
        s = " "
        while temp:
            s += f"{temp.data} <-> "
            temp = temp.prev
        return "None <->" + s +" None"

    def delete_at_begin(self):
        temp=self.head
        if self.tail == self.head:
            self.tail =None
            self.head=None
            return 
        if temp:
            self.head=temp.next
            self.head.prev=None
            del temp
        else:
            return "No DLL"
        return
         

    def delete_at_last(self):
        temp=self.tail
        if temp:
            self.tail=temp.next
            temp.prev.next=None
            del temp
        else:
            return "No DLL"
        return
    def __len__(self):
        count = 0
        temp =self.head
        while temp:
            temp=temp.next
            count+=1
        return count     

    def delete_at_index(self,index):
        temp=self[index]

        if not temp:
            print("pos doesnt exist")
            return
        if temp == self.head:
            self.delete_at_first()
            return
        if temp == self.tail:
            self.delete_at_last()
            return
        temp.prev.next=temp.next
        temp.next.prev=temp.prev
        del temp
        


obj=DLL()
obj.add_at_begin(10)
obj.add_at_begin(20)
obj.add_at_last(30)
obj.add_in_between(28,1)
obj.delete_at_begin()
obj.add_at_last(50)
obj.delete_at_last()
print(len(obj))


