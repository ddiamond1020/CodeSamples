"""
File: nodeFuncs.py

CPS 311 - Fall, 2022
Project 03 (Group Project)

Names:
-Alex McRandal
-Dani Diamond

Solution to Problems #8-11 on [Lambert] pp. 125
"""

from node import Node, TwoWayNode

def length(head):
    """Returns the number of items (i.e. a count)
    in the linked structure referred to by head."""

    count = 0
    current = head
    while current != None:
        current = current.next
        count += 1
    return count
    
def insert(index, newItem, head):
    """Inserts newItem at position in the linked structure
    referred to by head.  Returns a reference to the new
    structure."""

    # TODO:  Complete function insert here

    probe = head

    # Checking if there's a head value or if the index is 0
    # If either is true, it will add the newItem to the beginning
    if head == None or index <= 0:
        head = Node(newItem, head)
    else:
    # Walks through the linked structure for the position BEFORE or until
    # the next value is None.
        while index > 1 and probe.next != None:
            probe = probe.next
            index -=1

        probe.next = Node(newItem, probe.next)

    return head

def pop(index, head):
    """Removes the item at index from the linked structure
    referred to by head and returns the tuple (head, item)
    Precondition: 0 <= index < length(head)"""

    # TODO:  Complete function pop here
    #        Note: this function should return a tuple


def makeTwoWay(head):
    """Creates and returns a doubly linked structure that
    contains the items in the structure referred to by head."""

    # HeadDouble is the pointer to the doubly linked list
    headDouble = None
    # Tail is a helper variable to add to the list in constant time
    tail = None

    current = head
    while current != None:
        # First time adding to an empty TwoWay structure
        if headDouble == None:
            headDouble = TwoWayNode(current.data)
            tail = headDouble
        # Adding an item to a TwoWay structure with items in it
        else:
            tail.next = TwoWayNode(current.data, tail)
            tail = tail.next
        current = current.next

    return headDouble


# Prof J Note: The function below might help you test your functions
def printStructure(head):
    """Prints the items in the structure referred to by head."""
    probe = head
    while probe != None:
        print(probe.data, end = " ")
        probe = probe.next
    print()

def printTwoWayStructure(head):
    """Prints the items in the structure referred to by head twice.
    In order to showcase that head is a Doubly Link Structure"""
    print('Printing TwoWay Structure:')
    probe = head
    while probe != None:
        print(probe.data, end = ' ')
        if probe.next == None:
            break
        probe = probe.next
    print()

    while probe != None:
        print(probe.data, end = ' ')
        probe = probe.previous
    print()
        


if __name__ == "__main__": 
    
    """ Add additional test cases below as required to
    demonstrate that your functions work"""

    head = None
    # Add ten nodes to the beginning of the linked structure
    for count in range(1, 11):
        head = Node(count, head)

    # Test code below
    print('Linked structure 1:')
    printStructure(head)
    print('Length of linked structure:', length(head))
    print('Value of 22 inserted in index 3:')
    printStructure(insert(3, 22, head))
    printTwoWayStructure(makeTwoWay(head))
    
    print('\n')

    # Clear and add five nodes to the beginning of the linked structure
    head = None
    for count in range(5, 0, -1):
        head = Node(count, head)

    # Test code below
    print('Linked structure 2:')
    printStructure(head)
    print('Length of linked structure:', length(head))
    print('Value of 22 inserted at end:')
    printStructure(insert(12, 22, head))
    printTwoWayStructure(makeTwoWay(head))
    
    print('\n')

    # Clear linked structure
    head = None

    #Test code below
    print('Linked structure 3:')
    printStructure(head)
    print('Length of linked structure:', length(head))
    print('Value of 22 inserted in index 0:')
    printStructure(insert(0, 22, head))
    printTwoWayStructure(makeTwoWay(head))
    
    print('\n')
