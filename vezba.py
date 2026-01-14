import random
from datetime import date
from models.db import connection
from faker import Faker
faker = Faker()

#DRY (Don't Repet Yourself) - pravilo ne ponavljanja kodova
#SRP (Single responsibility) -pravilo smislenog rada funkcija

genres=["Mystery","Adventure","Fantasy","Horror"]
adjectives=["Forgotten","Uncovered"]
nouns=["Secret","Castle","Isle"]

def book_title(con):
    genre=random.choice(genres)
    adjective=random.choice(adjectives)
    noun=random.choice(nouns)
    author_name=faker.name()
    book_name=f"{adjective} {noun}: A {genre} by {author_name}"
    print(book_name)
    dob=faker.date_between(start_date=date(1950,1,1), end_date=date(2000,1,1))
    print(dob)

#insert_user, insert_book
def insert_user(con,name,dob):
    cursor = con.cursor()
    cursor.execute("INSERT INTO users (name,dob) VALUES (%s, %s)",(name,dob))
    con.commit()
    cursor.close()

def insert_book(con,name,genre,author):
    cursor = con.cursor()
    cursor.execute("INSERT INTO books (name,category) VALUES (%s, %s)",(name,genre,author))
    con.commit()
    cursor.close()

insert_user(connection,name="David",dob="1988-1-1")
insert_book(connection,name="Neka knjiga",genre="Adventure",author="Roj Kin")
book_title(connection)

