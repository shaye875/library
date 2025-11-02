from book import *
from logger import *
from user import *
from library import *
book_1 = Book("footboal","yakobi","mesi")
book_2 = Book("game of thrown","gorg","drama")
book_3 = Book("hary poter","now","fantazi")
user_1 = User(3151,"avi")
user_2 = User(368,"kobi")
libery_1 = Library()
libery_1.add_book(book_1)
libery_1.add_book(book_2)
libery_1.add_book(book_3)

libery_1.register_user(user_1)

libery_1.register_user(user_2)
print(book_1.get_is_avilable())
libery_1.perform_borrow(user_1.user_id,book_1.isdn)
print(book_1.get_is_avilable())
Library.show()
libery_1.perform_return(user_1.user_id,book_1.isdn)
print(book_1.get_is_avilable())
Library.show()
