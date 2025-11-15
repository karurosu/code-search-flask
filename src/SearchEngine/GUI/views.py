'''
Created on Aug 30, 2013

@author: karurosu
'''

from SearchEngine import app, engine
from flask import render_template, request

@app.route('/')
def hello_world():
    return render_template('index.html')

@app.route('/search/')
def doSearch():
    print request.form
    term = request.args.get('q', '')
    results = engine.doSearch(term)
    return render_template('results.html', term = term, results = results, count = len(results))