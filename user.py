
class User():
    def __init__(self, user_id, name, borrowed=None):
        self.user_id = user_id
        self.name = name
        self.borrowed = borrowed if borrowed is not None else []
         
    def borrow_book(self, book_id):
        self.borrowed.append(book_id)
    def return_book(self, book_id):
        self.borrowed.remove(book_id) 
    def view_borrowed(self):
        return self.borrowed

    


        