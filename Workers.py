import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, 'Workers.txt')

def login(username, password):
    for w in workers:
        if w['us_name'] == username and w['us_password'] == password:
            return True
    return False
   
def loadUsers(): 
    for line in open(FILE_PATH, 'r').readlines():
        if len(line) > 1:
            k = str2user(line)
            workers.append(k)
    print("File 'Workers' is okay")

def str2user(line): 
    p = line.strip().split("|")

    if len(p) < 6:
        return None

    return{
        'id': p[0],
        'name': p[1],
        'surname': p[2],
        'us_name': p[3],
        'us_password': p[4],
        'role': p[5]
    }


def user2str(w): 
    return f"{w['id']}|{w['name']}|{w['surname']}|{w['us_name']}|{w['us_password']}|{w['role']}"

print(__name__)      
workers = []
loadUsers()