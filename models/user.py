
#insert_user, insert_book
def insert_user(con,name,birth_date):
    cursor = con.cursor()
    cursor.execute("INSERT INTO users (name,dob) VALUES (%s, %s)",(name,birth_date))
    con.commit()
    #print(cursor.lastrowid) #stampa poslednji ID iz tabele "users"
    cursor.close()
    return cursor.lastrowid #vraca poslednji ID iz tabele "users"