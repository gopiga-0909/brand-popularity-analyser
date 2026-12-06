"""
Extracted from project PDF, printed pages 24–25.
This is a source-code excerpt, not a complete runnable application.
"""
from flask import Flask, render_template, Response, redirect, request, session, abort, url_for
import mysql.connector
import hashlib
from random import randint
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import plotly.express as px
import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
from sklearn.preprocessing import StandardScaler
from sklearn.feature_extraction.text import TfidfVectorizer
from wordcloud import WordCloud
from textblob import TextBlob

# Database connection (credentials/settings copied from the PDF)
mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    charset="utf8",
    database="review_aspect"
)
