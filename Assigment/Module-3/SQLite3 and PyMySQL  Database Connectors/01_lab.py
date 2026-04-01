#Write a Python program to connect to an SQLite3 database, create a table, insert data, and fetch data.
import sqlite3
conn=sqlite3.connect('sqlite.db')
conn.execute('''
             CREATE TABLE IF NOT EXISTS Student(
             s_id int primary key,
             s_name varchar(60),
             s_Qualification varchar(50),
             email varchar(50),
             city varchar(50),
             rollno int
             )''')
ins='''
    insert into Student(s_id,s_name,s_Qualification,email,city,rollno)
    values(3,'chetan','BCA','chetan@gmail.com','Surat',43)'''
conn.execute(ins)
conn.commit()
data=conn.execute("select *from Student")
for n in data:
    print(n)
conn.close()


