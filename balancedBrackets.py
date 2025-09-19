'''
write a function that takes a string made up of brackets and other optional characters
the function should return a boolean representing whether the string is balanced with regard to brackets
i.e. has the same number of opening brackets to closing brackets of the same type
'''

# create a node class
class Node():
    def __init__(self, bracket):
        self.bracket = bracket
        self.previous = None
    
# create a stack class
class BracketStack():
    def __init__(self):
        self.top = None

    # push to stack
    def pusher(self, bracket):
        if self.top == None: 
            self.top = Node(bracket)
        else: 
            current = self.top
            self.top = Node(bracket)
            self.top.previous = current

    def pop(self):
        if self.top == None: 
            print("stack empty")
            return None
        else: 
            current = self.top
            self.top = current.previous
            return current

##########################################

string = '([])(){}(())()()'
# print(string)


bracketString = BracketStack()
print(bracketString)


for i in range(len(string)):
    print(string[i])
    bracketString.pusher(string[i])

print(bracketString.top)
