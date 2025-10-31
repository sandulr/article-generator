import wikipedia
import mysql.connector


mydb = mysql.connector.connect(
  host="localhost",
  user="root",
  password="",
  database="posts"
)

mycursor = mydb.cursor()

mycursor2 = mydb.cursor()

sql = "INSERT INTO articles (title, description, url) VALUES (%s, %s, %s)"

ts = []

for i in ts:
    try:
        pl = wikipedia.page(i)

        mycursor2.execute("SELECT id FROM articles WHERE title='"+pl.title+"';")
        myresult = mycursor2.fetchone()
        if(myresult):
            print(myresult)
        else:
            content = pl.content
            val = [
                (pl.title, content, pl.url),
            ]
            mycursor.executemany(sql, val)
            mydb.commit()
            print(mycursor.rowcount, "was inserted.")
    except:
        print("An exception occurred")
    po = wikipedia.search(i)
    for one in po:
        print(one)
        try:
            p = wikipedia.page(one)

            mycursor2.execute("SELECT id FROM articles WHERE title='"+p.title+"';")
            myresult = mycursor2.fetchone()
            if(myresult):
                print(myresult)
            else:
                content = p.content
                val = [
                    (p.title, content, p.url),
                ]
                mycursor.executemany(sql, val)
                mydb.commit()
                print(mycursor.rowcount, "was inserted.")
        except:
            print("An exception occurred")