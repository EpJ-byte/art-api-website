#todo: create art works page

# ------------------------------------------ setup ------------------------------------------
# imports ------------------------------------------
from flask import Flask, render_template, url_for, redirect
from flask_bootstrap import Bootstrap5

import os
from dotenv import load_dotenv

from api_handler import ApiHandler

# variables ------------------------------------------
load_dotenv()
api_handler = ApiHandler()

# app ------------------------------------------
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
Bootstrap5(app)

# ------------------------------------------ page functions ------------------------------------------
@app.route('/')
def home_page():
    return render_template('index.html')

@app.route('/artworks/<page>')
def artworks_page(page):
    page = int(page)
    if page > api_handler.page_limit:
        page = page % api_handler.page_limit
        return redirect(url_for('artworks_page', page=page))

    api_handler.get_artwork_page(page)
    return render_template('artworks.html', artworks=api_handler.artworks, page=page)

if __name__ == '__main__':
    app.run(port=8000, debug=True)