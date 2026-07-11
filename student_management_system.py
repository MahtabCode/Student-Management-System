import sqlite3

conn=sqlite3.connect('students.db')
cur=conn.cursor()
cur.execute('''CREATE TABLE IF NOT EXISTS students(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT, roll TEXT UNIQUE, branch TEXT, cgpa REAL)''')
conn.commit()

def add():
    n=input('Name: '); r=input('Roll: '); b=input('Branch: '); c=float(input('CGPA: '))
    try:
        cur.execute('INSERT INTO students(name,roll,branch,cgpa) VALUES(?,?,?,?)',(n,r,b,c))
        conn.commit(); print('Added')
    except sqlite3.IntegrityError:
        print('Roll already exists')

def view():
    rows=cur.execute('SELECT * FROM students').fetchall()
    for row in rows: print(row)

def search():
    r=input('Roll: ')
    print(cur.execute('SELECT * FROM students WHERE roll=?',(r,)).fetchone())

def update():
    r=input('Roll: '); c=float(input('New CGPA: '))
    cur.execute('UPDATE students SET cgpa=? WHERE roll=?',(c,r)); conn.commit()

def delete():
    r=input('Roll: ')
    cur.execute('DELETE FROM students WHERE roll=?',(r,)); conn.commit()

while True:
    print('1.Add 2.View 3.Search 4.Update 5.Delete 6.Exit')
    ch=input('Choice: ')
    if ch=='1': add()
    elif ch=='2': view()
    elif ch=='3': search()
    elif ch=='4': update()
    elif ch=='5': delete()
    elif ch=='6': break
conn.close()
