from flask import Flask, render_template
from flask_cors import CORS

import config

from user.index import *

app = Flask(__name__)

CORS(app, supports_credentials=True)
app.config.from_object(config)
app.config['JSON_AS_ASCII'] = False
db.init_app(app)

# enregistrement
app.register_blueprint(user, url_prefix="/")

app.config["SECRET_KEY"] = 'TPmi4aLWRbyVq8zu9v82dWYW1'
# debug
app.run(debug=True)

@app.route('/', methods=['GET'])
def index():
    return render_template('login.html')


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)