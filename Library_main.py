import Workers
import Books
import matplotlib.pyplot as plt
from dateutil.relativedelta import relativedelta
import statistics
from datetime import datetime


def main():
    print()
    print( "Login, please enter your credentials")
    print( "====================")
    print()
    if not login():
        print( "\nSorry, you've entered wrong credentials.")
        return


    actions = {
    '1': ("Searching a book (by ID)", findBook),
    '2': ("Searching a book (by genre)", searchBooks),
    '3': ("Review of all books", listBooks),
    '4': ("Update book information", updateBook),
    '5': ("Add a new book", addBook),
    '6': ("Average point calculation", AvgPoint),
    '7': ("Point chart visualization", PointChart),
    '8': ("Number generator", NumGen),
}

komanda = '0'
while komanda != 'X':
    komanda = menu()
    
    if komanda in actions:
        description, func = actions[komanda]
        print(f"Executing: {description}")
        func()
    elif komanda != 'X':
        print("Invalid choice!")

print("Goodbye!")

def menu():
    printMenu()
    command = input(">> ")
    while command.upper() not in ('1', '2', '3', '4', '5', '6', '7', '8', '9', 'X'):
        print( "\nEntered an incorrect command..\n")
        printMenu()
        command = input(">> ")
    return command.upper()

def printMenu():
    print( "\Pick an option:")
    print( "  1 - Searching a book (by ID)")
    print( "  2 - Searching a book (by genre)")
    print( "  3 - Review of all books")
    print( "  4 - Edit book information")
    print( "  5 - Adding a new book.")
    print( "  6 - Average point.")
    print( "  7 - Points chart")
    print( "  8 - Number of genres.")
    print( "  x - Exit the program.")

def login():
    username = input("User name -> ")
    password = input("User password -> ")
    return Workers.login(username, password)


def findBook():
    print( "[1] Searching a book (by ID)\n")
    id = input("Enter ID number: ")
    b = Books.findBook(id)
    if b != None:
        print(Books.formatHeader())
        print(Books.formatBook(b))
    else:
        print("There is no book with that ID number", id)
    
    
def searchBooks():
    print( "[2] Searching a book (by genre)\n")
    genre = input("Enter a genre: ")
    bookList = Books.searchBooks('genre', genre)
    if len(bookList) == 0:
        print("Ne postoje takve knjige.")
    else:
        print(Books.formatHeader())
        print(Books.formatBooks(bookList))

def listBooks():
    print( "[3] Review of all books\n")
    sorted_books = Books.sortBooks('name') 
    print(Books.formatHeader())
    print(Books.formatBooks(sorted_books))


def updateBook():
    print( "[4] Edit book information\n")
    book_id = input("Enter an ID of a book ")
    b = Books.findBook(book_id)
    if b == None:
        print("There is no book with the given ID.")
    else:
        print(Books.formatHeader())
        print(Books.formatBook(b)) 
        
        new_val = input("Enter new points: ")
        while not new_val.isdigit() or int(new_val) <= 0:
            new_val = input("Please enter a valid positive number for points: ")
        b['points'] = int(new_val) 
        
        Books.saveBooks() 
        print("\nSuccessfully updated points for:", b['name'])
        

def addBook():
    print( "[5] Adding a new book\n")
    b = {}
    id = Books.maxId()
    b['id'] = str(id)
    b['name'] = input("Enter the name: ")
    b['genre'] = input("Enter the genre: ")
    b['author'] = input("Enter the author: ")
    b['year_of_publication'] = input("Enter year_of_publication: ")
    b['points'] = int(input("Enter points: "))
    Books.addBook(b)
    Books.saveBooks()
    
def AvgPoint():
    print( "[6] Average point\n")
    books = Books.allBooks()
    points = []
    for b in books:
        points.append(float(b['points']))
    avg = statistics.mean(points)
    print(f'Average point is: {avg:.2f}')

def PointChart():
    print( "[7] Points chart\n")
    books = Books.allBooks()
    name = []
    points = []
    for b in books:
        name.append(b['name'])
        points.append(float(b['points']))
    plt.figure(figsize=(15, 8)) 
    plt.bar(name, points)
    plt.xticks(rotation=90, fontsize=8)
    plt.tight_layout()
    plt.show()
   

def NumGen():
    print( "[8] Number of genres\n")
    books = Books.allBooks()
    genre_counts = {}
    for b in books:
        genre_counts[b['genre']] = genre_counts.get(b['genre'], 0) + 1
    
    plt.figure(figsize=(10, 10))
    plt.pie(genre_counts.values(), labels=genre_counts.keys(), autopct='%1.1f%%')
    plt.title("Distribution of Genres")
    plt.show()

   

print(__name__)    
if __name__ == '__main__':
    main()