import mysql.connector
import streamlit as st

#connection
conn = mysql.connector.connect(
    host="localhost",
    port="3306",
    user="root",
    password="",
    database="myDb"
)

c=conn.cursor()

#fetch data
def view_all_data():
    c.execute('SELECT * FROM insurance ORDER BY id DESC')
    data = c.fetchall()
    return data
