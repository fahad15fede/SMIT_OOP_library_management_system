class Book():
    def __init__(self,book_id, title, author, total_copies, available_copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.available_copies = available_copies
    def get_details(self):
        return f'Book-ID = {self.book_id}\nBook Title = {self.title}\nBook Author : {self.author}\nTotal copies : {self.total_copies}\nAvailable copies : {self.available_copies}'
    
    def is_available(self):
        if self.available_copies:
            return True
        return False
    def borrow_copy(self):
        if self.available_copies>0:
            self.available_copies-=1
    def return_copy(self):
        if self.available_copies < self.total_copies:
            self.available_copies+=1