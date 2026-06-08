#todo: make index.html
#todo: create artists page
#todo: create art works page
#todo: create api handler

# ------------------------------------------ setup ------------------------------------------
# imports ------------------------------------------
from flask import Flask, render_template, url_for, redirect, flash
from flask_bootstrap import Bootstrap5

from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, PasswordField, SelectField, DateField
from wtforms.validators import DataRequired, Email, Length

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


# ------------------------------------------ search form ------------------------------------------
class SearchForm(FlaskForm):
    search_query = StringField('Search:', validators=[DataRequired()])
    submit = SubmitField('🔍')


# ------------------------------------------ page functions ------------------------------------------
@app.route('/')
def home_page():
    return render_template('index.html')

@app.route('/artworks')
def artworks_page():
    return render_template('artworks.html', artworks=api_handler.get_artworks())

if __name__ == '__main__':
    app.run(debug=True)