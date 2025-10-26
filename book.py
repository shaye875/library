class Book:
    def __init__(self,title,author,isdn):
        self.title = title
        self.author = author
        self.isdn = isdn
    def is_available(self,available = None):
        if available == True:
            return True
        else:
            return False
b1 = Book("fotbuall","nadav yakobi","nothing")
b1.is_available(True)
print(b1.is_available(True))