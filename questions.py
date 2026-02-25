class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class sll:
    def __init__(self):
        self.head=None

#------- insertion --------
        
    def add__at__first(self,data):
        node=Node(data)
        node.next=self.head
        self.head=node 
        
    def add__at__last(self,data):
        node=Node(data)
        if self.head:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=node
        else:
            self.head=node

    def add__in__between(self,prev,data):
        node=Node(data)
        if self.head:
            temp=self.head
            while temp and temp.data!=prev:
                temp=temp.next
            if temp:
                nextnode=temp.next
                temp.next=node
                node.next=nextnode
            else:
                print("Node doesnt exist")
        else:
            print("singly linkedlist doesnt have any node")

    def add__at__index(self, index, data):
        if index < 0:
            print("not valid index")
        node = Node(data)
        if self.head:
            if index==0:
                self.add__at__first(data)
            else:
                temp=self.head
                for i in range(index-1):
                    if (not temp.next):
                        print("out of bounds")
                        break
                    temp=temp.next
                else:
                    node.next=temp.next
                    temp.next=node
        else:
            if index == 0:
                self.add__at__first(data)
            else:
                print("out of bounds")
                
#------deletion-----------
                
    def del__last(self):
        size=len(self)
        if size==0:
            print("no head")
        if size==1:
            print("cant dlt")
        else:    
            get__item = self[size-2]
            get__item.next=None

    def del__in__between(self, pos):
        size = len(self)
        if pos<0 or pos>=size:
            print("invalid pos")
            return
        if pos == 0:  
            self.delete__at__first()
            return
        get__item=self[pos-1]
        node__to__del=get__item.next
        get__item.next=node__to__del.next
        node__to__del.next=None

    def delete__at__first(self):
        temp=self.head
        self.head=temp.next
        del temp

    def delete__at__last(self):
        if self.head and self.head.next:
            temp=self.head
            while temp.next.next:
                temp=temp.next
            temp.next=None
        else:
            if self.head.next:
                self.head=None

        
#------ Magic functions------
                
    def __getitem__(self,pos):
        temp=self.head
        count=0
        while temp:
            if count==pos:
                return temp
            temp=temp.next
            count+=1
        else:
            print("no value at specified index")

    def __setitem__(self,pos,val):
        temp=self.head
        count=0
        while temp:
            if count==pos:
                temp.data=val
                return
            temp=temp.next
            count+=1
        else:
            print("invalid index")
        
    def __len__(self):
        count=0
        if self.head:
            temp=self.head
            while temp:
                count+=1
                temp=temp.next
        return count

    def __str__(self):
        temp=self.head
        s=""
        while temp:
            s+=f"{temp.data}"+"->"
            temp=temp.next
        return s+"None"
#--------search--------
    def search(self,val,start):
        temp=self.head
        if not self.head:
            raise ValueError("SLL doesn't exist")
        count=0
        while temp:
            if temp.data==val:
                return count
            temp=temp.next
            count+=1
        while temp:
            if temp.data==val:
                return count
            temp=temp.next
            count+=1
        else:
            return -1

#--------sorting----------

    def bubblesort(self):
        n = len(self)
        if n==1:
            return 
        
        for i in range(n):
            temp=self.head
            for j in range(n-(i+1)):
                if temp.data>temp.next.data:
                    temp.data,temp.next.data=temp.next.data, temp.data  
                temp=temp.next
                
    def mergesort(self):
        if not self.head or not self.head.next:
            return
        mid=self.get__middle(self.head)
        righthead=mid.next
        mid.next=None
        lefthead=self.head

        left=sll()
        right=sll()
        left.head=lefthead
        right.head=righthead
        left.mergesort()
        right.mergesort()
        leftsorted=left.head
        rightsorted=right.head
        self.head = self.merge(leftsorted, rightsorted)
        
    def merge(self,left,right):
        dummy=Node(0)
        tail=dummy
        while left and right:
            if left.data<=right.data:
                tail.next=left
                left=left.next
            else:
                tail.next=right
                right=right.next
            tail=tail.next
        if left:
            tail.next=left
            tail=tail.next
        if right:
            tail.next=right
            tail=tail.next
        return dummy.next
#--------helper functions-----------

    def get____middle(self,head):
        fast=head
        slow=head
        while fast.next and fast.next.next:
            slow=slow.next
            fast=fast.next.next
        return slow

    def reverse(self):
        temp=self.head
        preptr=None
        nextptr=None
        while temp:
            nextptr=temp.next
            temp.next=preptr
            preptr=temp
            temp=nextptr
        self.head= preptr
        
    def reverse____using__arr(self):
        arr=[]
        temp=self.head
        while temp:
            arr.append(temp.data)
            temp=temp.next
        index=0
        arr=arr[::-1]
##        print(arr)yield               
        temp=self.head
        while temp:
            temp.data=arr[index]
            index+=1
            temp=temp.next

    def duplicate(self):
      seen = set()
      temp = self.head
      while temp:
          if temp.data in seen:
              prev.next = temp.next  
          else:
              seen.add(temp.data)
              prev = temp
          temp = temp.next
        print(self)
            
obj=sll()
obj.add__at__first(70)
obj.add__at__first(20)
obj.add__at__first(40)
obj.add__at__first(20)
print(obj)
#obj.bubblesort()
obj.duplicate()

    
#add a function that adds element at specified index in linked list
