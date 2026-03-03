#pour répondre des questions 
import random
import time
import string

from sqlalchemy import and_

from exts import db
from flask import Blueprint, request, Response, jsonify, render_template, url_for, redirect, session
import json

from paper.model import Paper
from topic.model import Topic

paper = Blueprint('paper', __name__);

# Questions combined into test papers
# Datasheets
@paper.route('paper_list', methods=['GET', 'POST'])
def paper_list():
    paper_list = Paper.query.all()
    return render_template('paper_list.html', paper_list=paper_list)

# Afficher les résultats de la recherche papier
@paper.route('/paper/search', methods=['GET', 'POST'])
def search():
    keyword = request.args.get('keyword')
    paper_list = Paper.query.filter(
        Paper.id.like('%{keyword}%'.format(keyword=keyword))
    ).all()
    return render_template('paper_list.html', paper_list=paper_list)

# supprimer des données
@paper.route('/paper/remove', methods=['GET', 'POST'])
def remove():
    id = request.args.get('id')
    paper = Paper.query.filter(
        Paper.id == id
    ).first()
    db.session.delete(paper)
    db.session.commit()
    return redirect(url_for('paper.paper_list'))



# Afficher, mettre à jour, ajouter des données
@paper.route('/paper/add', methods=['GET', 'POST'])
def add():
    random_list = random.choices(string.ascii_uppercase + string.digits, k=8)
    id = ''.join(random_list)   
    topic_ids = request.args.get('topic_ids')
    open_flag = request.args.get('open_flag')
    paper = Paper(id=id, topic_ids=topic_ids, open_flag=open_flag)
    db.session.add(paper)
    db.session.commit()
    return "<script>alert('Veuillez obtenir le code={}');location.href='/issue/topic'</script>".format(id)

# Obtenir les informations du papier test correspondant et afficher
@paper.route('/paper/public', methods=['GET', 'POST'])
def public():
    id = request.args.get('id')
    paper = Paper.query.filter(
        Paper.id == id
    ).first()
    topic_ids = paper.topic_ids.split(',')
    open_flag = paper.open_flag.split(',')
    topic_list = Topic.query.filter(Topic.id.in_(topic_ids)).all()
    return render_template('paper_public.html', id=id, topic_list=topic_list, topic_ids=topic_ids, open_flag=open_flag)

# Mettre à jour le papier test : trouvez le papier test correspondant  
# et stockez-le dans la base de données afin que les utilisateurs puissent le voir
@paper.route('/paper/open', methods=['GET', 'POST'])
def open():
    id = request.args.get('id')
    open_flag = request.args.get('open_flag')
    paper = Paper.query.filter(
        Paper.id == id
    ).first()
    paper.open_flag = open_flag
    db.session.commit()
    return redirect(url_for('paper.public', id=id))

# afin que les students puissent voir + if code n'existe pas, faux, correct
@paper.route('/paper/student', methods=['GET', 'POST'])
def paper_student():
    id = request.args.get('id')
    paper = Paper.query.filter(
        Paper.id == id
    ).first()
    if paper == None:
        return id + 'Erreur de code !'
    topic_ids = paper.topic_ids.split(',')
    open_flag = paper.open_flag.split(',')
    topic_list = Topic.query.filter(Topic.id.in_(topic_ids)).all()
    return render_template('paper_student.html', id=id, topic_list=topic_list, topic_ids=topic_ids, open_flag=open_flag)

# Envoyer des paramètres lors de l'accès 
# et interroger le papier correspondant en fonction des paramètres
@paper.route('/paper/open_flag', methods=['GET', 'POST'])
def paper_open_flag():
    id = request.args.get('id')
    paper = Paper.query.filter(
        Paper.id == id
    ).first()
    return paper.open_flag
