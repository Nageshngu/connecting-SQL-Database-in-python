import psycopg2

#creating a table in the database
def Table():
  conn=psycopg2.connect(host="localhost",port="5432",database="postgres",user="postgres",password="Vishnu19#")
  cursor=conn.cursor()
  cursor.execute('''create TABLE employees(Name Text,ID int, Age int);''')

  print("Table created successfully.")
  conn.commit()
  conn.close()

#adding data to the table
def data():
   conn=psycopg2.connect(host="localhost",port="5432",database="postgres",user="postgres",password="Vishnu19#")
   cursor=conn.cursor()
   cursor.execute('''insert into employees(Name,ID,Age) values('John Doe',1,30);''')

   print("Data added successfully.")
   conn.commit()
   conn.close()

data()

#Adding input data from user

def  user_data():
    conn=psycopg2.connect(host="localhost",port="5432",database="postgres",user="postgres",password="Vishnu19#")
    cursor=conn.cursor()
    name=input("Enter name: ")
    id=int(input("Enter ID: "))
    age=int(input("Enter age: "))
    query='''insert into employees(Name,ID,Age) values(%s,%s,%s);'''
    cursor.execute(query, (name, id, age))
    print("Data added successfully.")
    conn.commit()
    conn.close()

user_data()

#fetching or extracting data from the table
def extract():
   conn=psycopg2.connect(host="localhost",port="5432",database="postgres",user="postgres",password="Vishnu19#")
   cursor=conn.cursor()
   cursor.execute('''select * from employees;''')
   print(cursor.fetchone())        #to fetch one record from the table
   show=cursor.fetchone()
   print(show[0],show[1],show[2],sep="\n")
   cursor.execute('''select name from employees where age=31;''')
   print(cursor.fetchall())       #to fetch all records from the table
   conn.commit()
   conn.close()
extract()

def delete():
  conn=psycopg2.connect(host="localhost",port="5432",database="postgres",user="postgres",password="Vishnu19#")
  cursor=conn.cursor()
  cursor.execute('''TRUNCATE TABLE employees;''')

  print("Table truncated successfully.")
  conn.commit()
  conn.close()
delete()