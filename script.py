import random

from faker import Faker
faker = Faker()
random_name=faker.name()
print(random_name)
#Zanr knjige:misterija,avantura
#Imenice:Tajna,Zamak
#Pridevi:Zaboravljena
#Naziv knjige moze biti: Misterija zaboravljenog zamka
#genres=["Mystery","Adventure","Fantasy","Horror"]
#adjectives=["Forgotten","Uncovered"]
#nouns=["Secret","Castle","Isle"]

#def book_title():
    #genre=random.choice(genres)
    #adjective=random.choice(adjectives)
    #noun=random.choice(nouns)
    #random_name=faker.name()
#predlog: Adjective Noun: a Genre book by random_name
    #book_name=f"{adjective} {noun}: A {genre} by {random_name}"
    #print(book_name)
#book_title()
