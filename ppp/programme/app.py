from flask import Flask, render_template
from flask_cors import CORS
#Référencer le fichier de configuration de la base de données
import config
#Référencer la bdd
from user.index import *
from topic.index import *
from paper.index import *

app = Flask(__name__)

CORS(app, supports_credentials=True)
app.config.from_object(config)
app.config['JSON_AS_ASCII'] = False
db.init_app(app)

# enregistrement
app.register_blueprint(user, url_prefix="/")
app.register_blueprint(topic, url_prefix="/")
app.register_blueprint(paper, url_prefix="/")
# Les champs chiffrés requis pour la session
app.config["SECRET_KEY"] = 'TPmi4aLWRbyVq8zu9v82dWYW1'
# debug
#Index
@app.route('/', methods=['GET'])
def index():
    return render_template('login.html')


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5555, debug=True)

