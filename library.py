import datetime
from logger import *
from book import *
from user import *
from datetime import *
from systemadmin import *
class Library:
    max_borrow_day = 14
    def __init__(self):
        self.books = {}
        self.users = {}

    def register_user(self,user):
        self.users[user.user_id] = user
    def add_book(self,book):
        self.books[book.isdn] = book
    def perform_borrow(self, user_id: str, isbn: str) -> None:



        if user_id in self.users.keys() and self.books[isbn].get_is_avilable() == True:
           self.users[user_id].borrowed_books.append(self.books[isbn])
           self.books[isbn].set_is_available(False)

           Logger.log_action("borrow",{user_id,isbn})
           SystemAdmin.update_transactions_count()
    @staticmethod
    def show():
        print(Logger.log)
        print(SystemAdmin.total_transactions)

    def perform_return(self, user_id: str, isbn: str) -> None:
        if user_id in self.users.keys() and self.books[isbn].get_is_avilable() == False:
            self.books[isbn].set_is_available(True)
            Logger.log_action("return", {user_id, isbn})
            SystemAdmin.update_transactions_count()






































#     max_borrow_dais = 14
#     dicti = {}
#     count = 0
#     def __init__(self):
#         self.books = {}
#         self.users = {}
#
#     def register_user(self,user):
#         self.users[user.user_id] = user
#
#     def add_book(self,book):
#         self.books[book.isdn] = book
#
#     @staticmethod
#     def log_action(action_type: str, details):
#         Library.dicti["time"] = datetime.now()
#         Library.dicti["action_type"] = {details}
#     @classmethod
#     def update_transactions_count(cls) -> None:
#         cls.count+=1
#     @classmethod
#     def report_stats(cls):
#         print(cls.count)
#     def perform_return(self, user_id, isbn):
#         assert user_id in self.users
#         assert isbn in self.books
#         user = self.users[user_id]
#         book = self.books[isbn]
#         if book.set_is_avilable == True:
#          if book not in user.borrowed_books: raise
#          user.return_book(book)
#          book.is_available = True
#          Library.log_action("RETURN",{user_id,isbn})
#          Library.update_transactions_count()
# b1 = Book("dd","ff","rr")
# b2 = Book("pp""oo","ii","tt")
# b3 = Book("ee","ww","aa")
# u1 = User("23","pop")
# u2 = User("87","uyu")
# l1 = Library()
# l1.register_user(u1)
# l1.register_user(u2)
# l1.add_book(b1)
# l1.add_book(b2)
# l1.add_book(b3)
# l1.perform_return(u1.user_id,b1.isdn)
# print(Library.dicti)
# Library.report_stats()



