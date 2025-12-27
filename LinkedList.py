# LAB4
# REMINDER: The work in this assignment must be your own original work and must be completed alone.

class Node:   # You are not allowed to modify this class
    def __init__(self, value=None):  
        self.next = None
        self.value = value
    
    def __str__(self):
        return f"Node({self.value})"

    __repr__ = __str__

class Malloc_Library:

    """
    ** This is NOT a comprehensive test sample, test beyond this doctest
    >>> lst = Malloc_Library()
    >>> lst
    <BLANKLINE>
    >>> lst.malloc(5)
    >>> lst
    None -> None -> None -> None -> None
    >>> lst[0] = 23
    >>> lst
    23 -> None -> None -> None -> None
    >>> lst[0]
    23
    >>> lst[1]
    >>> lst.realloc(1)
    >>> lst
    23
    >>> lst.calloc(5)
    >>> lst
    0 -> 0 -> 0 -> 0 -> 0
    >>> lst.calloc(10)
    >>> lst[3] = 5
    >>> lst[8] = 23
    >>> lst
    0 -> 0 -> 0 -> 5 -> 0 -> 0 -> 0 -> 0 -> 23 -> 0
    >>> lst.realloc(5)
    >>> lst
    0 -> 0 -> 0 -> 5 -> 0
    >>> other_lst = Malloc_Library()
    >>> other_lst.realloc(9)
    >>> other_lst[0] = 12
    >>> other_lst[5] = 56
    >>> other_lst[8] = 6925
    >>> other_lst[10] = 78
    Traceback (most recent call last):
    ...
    IndexError
    >>> other_lst.memcpy(2, lst, 0, 5)
    >>> lst
    None -> None -> None -> 56 -> None
    >>> other_lst
    12 -> None -> None -> None -> None -> 56 -> None -> None -> 6925
    >>> temp = lst.head.next.next
    >>> lst.free()
    >>> temp.next is None
    True
    >>> lst1=Malloc_Library()
    >>> lst2=Malloc_Library()
    >>> lst3=Malloc_Library()
    >>> lst1.calloc(3)
    >>> lst2.malloc(6)
    >>> lst3.realloc(5)
    >>> lst1
    0 -> 0 -> 0
    >>> lst2
    None -> None -> None -> None -> None -> None
    >>> lst3
    None -> None -> None -> None -> None
    >>> lst1[1] = 65
    >>> lst1[2] = 123
    >>> lst2[6] = 41
    Traceback (most recent call last):
    ...
    IndexError
    >>> lst2[3] = lst1[2]
    >>> lst2[0] = lst1[2]
    >>> lst2[5] = lst1[2]*9
    >>> lst2[1] = 23
    >>> lst1
    0 -> 65 -> 123
    >>> lst2
    123 -> 23 -> None -> 123 -> None -> 1107
    >>> lst2.memcpy(3, lst3, 0, 4)
    >>> lst3
    123 -> None -> 1107 -> None -> None
    >>> lst3.memcpy(2, lst1, 2, 1)
    >>> lst1
    0 -> 65 -> 1107
    >>> lst2.realloc(2)
    >>> lst1
    0 -> 65 -> 1107
    >>> lst2
    123 -> 23
    >>> lst3
    123 -> None -> 1107 -> None -> None
    >>> lst2.memcpy(2, lst3, 3, 3)
    >>> lst3
    123 -> None -> 1107 -> None -> None
    >>> lst2.memcpy(0, lst3, 3, 3)
    >>> lst3
    123 -> None -> 1107 -> 123 -> 23
    >>> lst2
    123 -> 23
    >>> lst1.realloc(2)
    >>> lst1
    0 -> 65
    >>> lst1.realloc(1)
    >>> lst1
    0
    >>> lst2.memcpy(1, lst1, 0, 2)
    >>> lst1
    23
    >>> lst2
    123 -> 23
    >>> lst3
    123 -> None -> 1107 -> 123 -> 23
        """

    def __init__(self): # You are not allowed to modify the constructor
        self.head = None
    
    def __repr__(self):  # You are not allowed to modify this method
        current = self.head
        out = []
        while current != None:
            out.append(str(current.value))
            current = current.next
        return " -> ".join(out)

    __str__ = __repr__
    
    def __len__(self):
        # --- YOUR CODE STARTS HERE
        def RecursionCount(current):
            #returns after going through list
            if current is None:
                return 0
            #adds one per every number in list
            return 1 + RecursionCount(current.next)
        return RecursionCount(self.head)
         

    
    def __setitem__(self, pos, value):
        # --- YOUR CODE STARTS HERE
        #makes sure pos is an index within list
        if pos >= 0 and pos < len(self):
            current=self.head
            prev = None
            count = 0
            while current is not None:
                #sees when the index and position lines up
                if (pos == count) or (pos == 0 and count == 0):
                    #new node needs to be created with every while loop for setting to work
                    nn = Node(value)
                    if count == 0:
                        #head needs updateing if first index is replaced
                        self.head = nn
                        nn.next = current.next
                    else:
                        #cuts off curent and replaces it with new node
                        prev.next = nn
                        #puts everything after current as after new node
                        nn.next = current.next
                    #need to update tail if replacing the last index in list
                    if current.next is None:
                       self.tail = nn
                else:
                    #move on to next position if pos and index do not match
                    prev = current
                    current = current.next
                count += 1
        else:
            raise IndexError


    def __getitem__(self, pos):
        # --- YOUR CODE STARTS HERE
        #makes sure pos is in index range of list
        if pos >= 0 and pos < len(self):
            current = self.head
            count = 0
            while current is not None:
                #finds the index that matches position and returns the value
                if pos == count:
                    return current.value
                current = current.next
                count += 1
        else:
            raise IndexError
    

    def malloc(self, size):
        # --- YOUR CODE STARTS HERE
        if len(self) != 0:
            #every time this is called the list needs to start over
            self.free()
        #adds nodes as many times as size
        for num in range(size):
            #need to declare new node with every loop
            nn = Node(None)
            if len(self) == 0:
                #creates new head and tail
                self.head = nn
                self.tail = nn
            else:
                #adds on new node at end of list
                self.tail.next = nn
                self.tail = nn


    def calloc(self, size):
        # --- YOUR CODE STARTS HERE
        if len(self) != 0:
            #every time this is called the list needs to start over
            self.free()
        #adds nodes as many times as size
        for num in range(size):
            #need to declare new node with every loop
            nn = Node(0)
            if len(self) == 0:
                #creates new head and tail
                self.head = nn
                self.tail = nn
            else:
                #adds on new node at end of list
                self.tail.next = nn
                self.tail = nn


    def free(self):
        # --- YOUR CODE STARTS HERE
        current = self.head
        #goes through list
        while current is not None:
            #isolates the next item
            tempValue = current.next
            #set the item equal to none
            current.next = None
            #skips over the none point and moves onto next spot in list
            current = tempValue
        #These never got touched so they need to be changed manually
        self.head = None
        self.tail = None


    def realloc(self, size):
        # --- YOUR CODE STARTS HERE
        if size == 0:
            #if size is 0 then everything in list must be removed
            self.free()
        elif size < len(self):
            current = self.head
            pos = 0
            #goes through til you get to the index you want
            while pos < (size - 1):
                current = current.next
                pos += 1
            #unlink the rest of the list after it
            current.next = None
        elif size > 0 and len(self) == 0:
            #grows the list if the list has nothing in it
            self.malloc(size)
        elif size > len(self):
            current=self.head
            pos = 0
            #finds the end of the list
            while current.next is not None:
                current = current.next
                pos +=1
            #finds the amount of indexs that need to be added to get to size
            afterPos = size - pos
            #add on those new nodes at the end of list
            for index in range(afterPos):
                nn = Node(None)
                self.tail.next = nn
                self.tail = nn
                
 



    def memcpy(self, ptr1_start_idx, pointer_2, ptr2_start_idx, size):
        # --- YOUR CODE STARTS HERE
        #makes sure that both lists are objects
        if isinstance(self, Malloc_Library) and isinstance(pointer_2, Malloc_Library):
            #malloc, realoc, and collac had to have been called if the lists have length
            if len(self) != 0 and len(pointer_2) != 0:
                #set size to length of original list if size is bigger than it
                if size > len(self):
                    size = len(self)
                #makes sure the indexes are within the lists
                if ((ptr2_start_idx >= 0) and (ptr2_start_idx < len(pointer_2))) and ((ptr1_start_idx < len(self)) and (ptr1_start_idx >= 0)):
                    pos1 = ptr1_start_idx
                    pos2 = ptr2_start_idx
                    #if indexes is bigger than variable size but still within the list
                    #count is how you makes sure the right amount of indexes are copyed over
                    count = 0
                    while (pos2 < size or count < size) and pos1 < len(self):
                        #changes the value in the list to the new copied value from the original list
                        pointer_2.__setitem__(pos2, self.__getitem__(pos1))
                        #all the adds move up positiions and adding count makes it get closer to size
                        pos1 += 1
                        pos2 += 1
                        count += 1


    


def run_tests():
    import doctest
    doctest.testmod(verbose=True)
     

if __name__ == "__main__":
     run_tests()