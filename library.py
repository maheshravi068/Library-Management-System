import os
import mysql.connector

con=mysql.connector.connect(
    host="localhost",
    user="root",
    password=os.getenv("DB_password"),
    database="library"
    )

if con.is_connected():
    print("MySQL Connected Successfully!")
    mycursor=con.cursor()

def add_book():
    book_name=input("Enter Book name:")
    author=input("Enter author name:")
    price=int(input("Enter Book price:"))


    sql="insert into Books(book_name,author,price)values(%s,%s,%s)"
    values=(book_name,author,price)
    mycursor.execute(sql,values)
    con.commit()
    print("Book Added Successsfully")

def update_book():
    book_id=input("Enter Book ID:")
    new_price=int(input("Enter New price:"))

    sql="update Books set price = %s where book_id = %s"
    values = (new_price, book_id)
    mycursor.execute(sql, values)
    con.commit()
    print("Book price update Successsfully")

def delete_book():
    book_id=int(input("Enter the ID:"))

    sql="delete from Books where book_id =%s"
    values=(book_id,)
    mycursor.execute(sql, values)
    con.commit()
    print("student details deleted")
    
def view_book():
    sql = "select * from Books"
    mycursor.execute(sql)

    result = mycursor.fetchall()

    if result:
        print("\n===== Available Books =====")

        for book in result:
            print("Book ID:", book[0])
            print("Book Name:", book[1])
            print("Author:", book[2])
            print("Price:", book[3])
            print("----------------------")
    else:
        print("No books available")


        
def search_book():
    book_name = input("Enter Book Name to Search:")

    sql = "select * from Books where book_name LIKE %s"
    values = ("%" + book_name + "%",)

    mycursor.execute(sql, values)
    result = mycursor.fetchall()

    if result:
        print("\n===== Search Results =====")

        for book in result:
            print("Book ID:", book[0])
            print("Book Name:", book[1])
            print("Author:", book[2])
            print("Price:", book[3])
            print("----------------------")
    else:
        print("Book Not Found")




while True:
    print("/n=====Library Management System=====")
    print("1.Add Book")
    print("2.Update Book")
    print("3.delete Book")
    print("4.view Book")
    print("5.Search Book")
    print("6.Exit")

    choice=input("Enter your Choice:")

    if choice == "1":
        add_book()

    elif choice == "2":
        update_book()

    elif choice == "3":
        delete_book()
    elif choice == "4":
        view_book()
    elif choice == "5":
        search_book()    

    elif choice == "6":
        print("Thank You")
        break
    else:
        print("invalid choice")
        mycursor.close()
        con.close()

            























