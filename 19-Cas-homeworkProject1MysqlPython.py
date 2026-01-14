
from models.db import connection
from models.book import * #zvezdica znaci da smo ucitali sve knjige
from models.user import insert_user

choice=None
while choice is None or choice=="" :
    choice=input("What do you want to do? \n 1. Create random book \n 2. Show books \n "
                 "3. Show book by ID \n 4. Delete a book")
    if choice=="1":
        genre=generate_random_genre()
        author=generate_random_author()
        title=book_title(genre,author)
        dob=generate_random_dob()
        user=insert_user(connection,author,dob)
        insert_book(connection, title,genre, user)
        print("Created a new book called: {title}")

    elif choice=="2":
        books=get_all_books(connection)
        print(books)

    elif choice=="3":
        book_id=None
        while book_id is None :
            book_id=int(input("Enter a book id"))
            #proveravamo da li ta knjiga postoji, pa je ponda prikazujemo
            book=get_book_by_id(connection,book_id)
            if book:
                print(book)
            else:
                print("Book not found, try again")
                book_id=None

    elif choice=="4":
        book_id = None
        while book_id is None:
            book_id = int(input("Enter a book id"))
            delete_book_by_id(connection,book_id)

    else:
        choice=None


#20-Cas-Nastavak-Project II
#1)Pravimo vezu izmedju Books i Users tabela(obrisati sve knjige iz
# Books,potom pretvaramo tip Varchar u INT iz Author u Books,
# i povezujemo tabele preko funkcije Foreign Key)
#2)Pravimo funkciju koja izlistava sve knjige iz tabele Books:
#get_all_books i koristimo fetchall za izlistavanje svih knjiga
#3)Pretvori sve rezultate koje imamo u Dictionary: preko import
#pymysql,pa u connection pisemo cursorclass=pymysql.cursors.DictCursor
#4)Pravimo novi folder i nove py.files kako bi glavni kod (main)
#podelili u vise drugih kodova-sredjujemo sve ono sto smo napisali
#tj. pravimo Modele

#Vezba:korisnik treba upisati broj 1 ili 2 u zavi-
#snosti od toga sta zeli da uradi:
#1-napravi random knjigu
#2-prikazi knjige






