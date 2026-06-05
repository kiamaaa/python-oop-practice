class Book:
    def __init__(self, title, page_count):
        self.title = title
        self.page_count = page_count

    def turn_page(self):
        print("Flipping the page...wow, you read fast")

title_input = input("Enter book's title: ")
pages_input = input("Enter page number: ")


try:
    page_count = int(pages_input)
    
    my_book = Book(title_input, page_count)
    
    my_book.turn_page()
except ValueError:
    print("page_count must be an integer")



class Coffee:
    def __init__(self,size,price):
        self.size=size
        self.price=price

    def tip(self):
        print("This coffee is great.here's a tip!")
        self.price +=1

size_input=input("Enter Coffee size:")  
price_input=float(input("Enter Coffee price:"))      

if size_input != "Small"  and size_input != "Medium" and size_input!= "Large":
    print("size must be Small,Medium or Large")
else:    
    coffee_details=Coffee(size_input,price_input)
    coffee_details.tip()
