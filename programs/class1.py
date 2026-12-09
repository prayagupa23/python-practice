# Class 1 program
class Book:
    def __init__(self,title,author,price):
        self.title = title
        self.author = author
        self.price = price
    def display_details(self):
        print("Book Title:",self.title)
        print("Book Author:",self.author)
        print("Book Price:",self.price)

#creating objects
b1 = Book("Chanakya In You","Radhakrishnan",500)
b2 = Book("Harry Potter","JK Rowling",2000)

#Book 1 Details
print("Book 1 Details:")
b1.display_details()

#Book 2 Details
print("\nBook 2 Details:")
b2.display_details()