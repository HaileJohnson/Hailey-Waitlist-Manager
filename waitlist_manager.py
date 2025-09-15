# Create a Node class to represent each customer in the waitlist
class Node:
    '''
    A class representing a node in a linked list.
    Attributes:
        name (str): The name of the customer.
        next (Node): A reference to the next node in the list.
    '''
    def __init__(self, name):
        self.name = name
        self.next = None
        




# Create a LinkedList class to manage the waitlist
class LinkedList:
    '''
    A class representing a linked list to manage a waitlist.
    Attributes:
        head (Node): The first node in the linked list.
    Methods:
        add_front(name): Adds a customer to the front of the waitlist.
        add_end(name): Adds a customer to the end of the waitlist.
        remove(name): Removes a customer from the waitlist by name.
        print_list(): Prints the current waitlist.
    '''
    def __init__(self):
        self.head  = None

    def add_front(self, name):
        new_node = Node(name)
        new_node.next = self.head
        self.head = new_node

    def add_end(self, name):
        new_node = Node(name)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def remove(self, name):
        current = self.head
        previous = None

        while current:
            if current.name == name:
                if previous:
                    previous.next = current.next
                else:
                    self.head = current.next
                return True
            previous = current
            current = current.next
        return False
    
    def print_list(self):
        current = self.head
        if not current:
            print("Waitlist is Empty, no customers.")
            return
        print("Current Waitlist:")
        while current:
            print(f"-{current.name}")
            current = current.next
        
    


def waitlist_generator():
    waitlist = LinkedList()
    # Create a new linked list instance
    
    while True:
        print("\n--- Waitlist Manager ---")
        print("1. Add customer to front")
        print("2. Add customer to end")
        print("3. Remove customer by name")
        print("4. Print waitlist")
        print("5. Exit")
        
        choice = input("Choose an option (1–5): ")
        
        if choice == "1":
            name = input("Enter customer name to add to front: ")
            waitlist.add_front(name)
            print(f"{name} added to the front of the waitlist.")
            # Call the add_front method
            

        elif choice == "2":
            name = input("Enter customer name to add to end: ")
            waitlist.add_end(name)
            print(f"{name} added to the end of the waitlist.")
            # Call the add_end method
            

        elif choice == "3":
            name = input("Enter customer name to remove: ")
            if waitlist.remove(name):
                print(f"{name} has been removed from the waitlist")
            else: 
                print(f"{name} not found in the waitlist.")
            # Call the remove method
            
            
        elif choice == "4":
            print("Current waitlist:")
            waitlist.print_list()
            # Print out the entire linked list using the print_list method.
            
            
            

        elif choice == "5":
            print("Exiting waitlist manager.")
            break
        else:
            print("Invalid option. Please choose 1–5.")

# Call the waitlist_generator function to start the program
if __name__ == "__main__":
    waitlist_generator()

'''
Design Memo: Write Your Design Memo Include a 200–300 word response in your code or in a .txt file:
- How does your list work?
My linked list works by creating nodes that hold customer names and 
a reference to the next node in the list. The linkedList class organizes the list of customers
and allows me to add or remove customers from either the front or the end, or remove them directly
by name. A custom linked list lets the user efficiently insert or delete any of its elements without
needing to shift other elements, as would happen in an array or a standard list. 

- What role does the head play?
The head is the beginning of the linked list. It allows the user to 
access the entire list starting at the first node all the way to the end, like a chain.
The first code I refer to "self.head = none" ensures the list starts empty. 
Every reference of self.head after that allows me to call or modify the list.

- When might a real engineer need a custom list like this?
one instance a real engineer might use a custom list is if they are logging data in real time.
For example, if they are tracking user activity on a website, they might want to store
the most reacent user actions at the front of the list for quick access. 
Another example is if they are managing a scheduler or a waitlist, like this one, that has frequent
updates and changes.
'''