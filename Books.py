import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, 'Books.txt')

def loadBooks():
    for line in open(FILE_PATH, 'r').readlines():
        if len(line) > 1:
            b = str2Book(line)
            books.append(b)
    print("File 'Books' is okay")


def saveBooks():
    fajl = open(FILE_PATH, 'w')
    for b in books:
        fajl.write(book2str(b))
        fajl.write('\n')
    fajl.close()


def findBook(index): 
    for b in books:
        if b['id'] == index:
            return b
    return None
    

def searchBooks(field, value): 
    result = []
    for b in books:
        if b[field].upper() == value.upper():
            result.append(b)
    return result

def addBook(b): 
    books.append(b)
    
def updateBook(index, b): 
    books[index] = b


def str2Book(line):
    p = line.strip().split("|")

    if len(p) < 6:
        return None

    return{
        'id': p[0],
        'name': p[1],
        'genre': p[2],
        'author': p[3],
        'year_of_publication': p[4],
        'points': int(p[5])
    }

def book2str(b):    
    return f"{b['id']}|{b['name']}|{b['genre']}|{b['author']}|{b['year_of_publication']}|{b['points']}"
     
def maxId():
    return len(books) + 1

def formatHeader():
    return \
      "{0:<5}|{1:<45}|{2:<20}|{3:<25}|{4:<10}|{5:<10}\n".format("Id", "Name", "Genre", "Author", "Year", "Points") + \
      "-"*120

def formatBook(b):
    return "{0:<5}|{1:<45}|{2:<20}|{3:<25}|{4:<10}|{5:<10}".format(
      b['id'],
      b['name'],
      b['genre'],
      b['author'],
      b['year_of_publication'],
      b['points'])

def formatBooks(booksList):
    result = ""
    for b in books:
        result += formatBook(b) + '\n'
    return result

def formatAllBooks():
    result = ''
    for b in books:
        result += "{0:8}|{1:10}|{2:12}|{3:10}|{4:10}|{5:20}".format(
      b['id'],
      b['name'],
      b['genre'],
      b['author'],
      b['year_of_publication'],
      b['points'] + '\n')
    return result


def allBooks():
    return books    

    
def sortBooks(key):
    return sorted(books, key = lambda x: x[key])
    
print(__name__)  
books = []
loadBooks() 
