import sqlite3
import pandas as pd


def create_table(conn):
    curr = conn.cursor()
    sql = (""" CREATE TABLE IF NOT EXISTS users ( 
    id INTEGER PRIMARY KEY AUTOINCREMENT, 
    username TEXT NOT NULL UNIQUE, 
    password_hash TEXT NOT NULL """) 
    curr.execute(sql) 
    conn.commit()   

def add_user(conn,name,hash_password):
  curr = conn.cursor()
  sql = """ INSERT INTO users (username, password_hash) Values (?, ?)"""
  param = (name, hash_password)
  curr.execute(sql,param) 
  conn.commit()


def get_all_users(conn):
   curr = conn.cursor()
   sql = 'SELECT * FROM users"'
   curr.execute (sql)
   users = curr.fetchall()
   return users



def migrate_all_users(conn):
    with open ('DATA/users.txt') as f:
        users = f.readlines()

    for user in users:
            name, hash = user.strip().split(',')
            print(name, hash)
            add_user(conn,name,hash)
    conn.close


conn = sqlite3.connect ('DATA/intelligence_platform.db')
print(get_all_users)

