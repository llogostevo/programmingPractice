'''
write a function that takes a string made up of brackets and other optional characters
the function should return a boolean representing whether the string is balanced with regard to brackets
i.e. has the same number of opening brackets to closing brackets of the same type
'''

# create a node class
def Node():
    def __init__(self, bracket):
        bracket = self.bracket
        self.previous = None
    
# create a stack class
def BracketStack():
    def __init__(self):
        self.top = None

    # push to stack
    def pusher(self, bracket):
        if self.top == None: 
            self.top = Node(self.bracket)
        else: 
            current = self.top
            self.top = Node(self.bracket)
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
print(string)

bracketString = BracketStack()
print(bracketString)

# why is the push method not available? 
print(dir(bracketString))

for i in range(len(string)):
    print(string[i])
    bracketString.pusher(string[i])

print(bracketString.top)
