import random
from datetime import date
from faker import Faker
faker = Faker()

genres=["Mystery","Adventure","Fantasy","Horror"]
adjectives=["Forgotten","Uncovered"]
nouns=["Secret","Castle","Isle"]

def generate_random_dob():
    return faker.date_between(start_date=date(1950,1,1), end_date=date(2000,1,1))

def generate_random_genre():
    return random.choice(genres)

def generate_random_author():
    return faker.name()

def book_title(book_genre,book_author):
    adjective=random.choice(adjectives)
    noun=random.choice(nouns)
    return f"{adjective} {noun}: A {book_genre} by {book_author}"

def insert_book(con,name,book_genre,book_author):
    cursor = con.cursor()
    cursor.execute("INSERT INTO books (name,category,author) VALUES (%s, %s, %s)",(name,book_genre,book_author))
    con.commit()
    cursor.close()

def get_all_books(con): #funkcija koja izlista sve knjige iz Books
    cursor = con.cursor()
    cursor.execute("SELECT * FROM books")
    con.commit()
    results = cursor.fetchall() #hvatamo sve rezultate iz Books
    cursor.close()
    return results

def get_book_by_id(con,book_id):
    cursor = con.cursor()
    cursor.execute("SELECT * FROM books WHERE id = %s",book_id)
    con.commit() #ova logika uzima knjigu iz baze na osnovu ID broja
    results = cursor.fetchone()
    cursor.close()
    return results

def delete_book_by_id(con,book_id):
    cursor = con.cursor()
    cursor.execute("DELETE FROM books WHERE id = %s", book_id)
    con.commit()  # ova logika brise iz books baze knjigu na osnovu ID broja
    cursor.close()
