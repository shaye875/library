from book import *
class User:
    def __init__(self,user_id,name):
        self.user_id = user_id
        self.name = name
        self.borrowed_books = []
    def borrow_book(self,book):
        if book.set_is_avilable() == True:
            print("done")
            self.borrowed_books.append(book)
        else:
            print("is not avaible")
    def return_book(self,book):
        self.borrowed_books.remove(book)
us = User(34,"avi")
us.borrow_book(b1)
