import pymysql
connection = pymysql.connect(host='localhost',
                             user='root',password='exoreus',
                             db='library',port=3306,
                             cursorclass=pymysql.cursors.DictCursor)
        #DictCursor=sve rezultate koje dobijas pretvori u Dictionary
if connection.open:
    print("Connection established")