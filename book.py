class Book:
    def __init__(self,title,author,isdn,is_availibla = True):
        self.title = title
        self.author = author
        self.isdn = isdn
        self.__is_available = is_availibla
    def get_is_available(self,available):
        if available == True:
            self.__is_available = True
        else:
            self.__is_available = False
    def set_is_avilable(self):
        return self.__is_available
    def __str__(self):
        return f"the title is {self.title} the auther is {self.author} the isdm is {self.isdn}"
b1 = Book("fotbuall","nadav yakobi","nothing")
b1.get_is_available(False)


