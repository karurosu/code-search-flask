from flask import Flask
from SQLSearchEngine import engine

app = Flask(__name__)

import GUI.views
