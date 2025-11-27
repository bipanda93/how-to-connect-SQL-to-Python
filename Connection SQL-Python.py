#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Nov 26 11:21:20 2025

@author: macbook
"""

!pip install psycopg2-binary

#Connexion aux bases de données SQL
from sqlalchemy import create_engine
import pandas as pd
import psycopg2 as pg

conn = pg.connect(host='localhost', user='postgres', password='Ulrich1993', dbname = 'SQL 1')

try:
    cur.execute("SELECT datname FROM pg_database;")
    for row in cur.fetchall():
        print(row[0])
except Exception as e:
    print(e)
    conn.rollback()
    
# Commande SQL
sql_query = '''select*from film LIMIT 5;'''

#Lecture de la requete SQL avec pandas 
df = pd.read_sql(sql_query, conn)

#affichage du dataframe
df.head()