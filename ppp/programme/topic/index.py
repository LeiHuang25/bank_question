#Présentation des questions
import random
import os
import time

from sqlalchemy import and_

from exts import db
from flask import Blueprint, request, Response, jsonify, render_template, url_for, redirect, session
import json

from tag.model import Tag
from topic.model import Topic,topic_tag




topic = Blueprint('topic', __name__);

#la liste des données des quesitons                 
@topic.route('topic_list', methods=['GET', 'POST'])
def topic_list():
    topic_list = Topic.query.all()
    return render_template('topic_list.html', topic_list=topic_list, topic_tag= topic_tag,Tag=Tag)

@topic.route('/get_questions_by_tags', methods=['POST'])
def get_questions_by_tags():
    data = request.json
    tag_ids = data.get('tag_ids')
    questions = []
    for tag_id in tag_ids:
        tag = Tag.query.filter_by(id=tag_id).first()
        for question in tag.topics:
            question_dict = {
                'id': question.id
            }
            question_tuple = tuple(question_dict.items())
            questions.append(question_tuple)
    questions = list(set(questions))
    questions = [dict(question) for question in questions]
    return jsonify({'questions': questions})



@topic.route('/issue/topic', methods=['GET', 'POST'])
def issue_list():
    topic_list = Topic.query.all()
    return render_template('issue_list.html', topic_list=topic_list,Tag=Tag)


# rechercher par nom
@topic.route('/topic/search', methods=['GET', 'POST'])
def search():
    keyword = request.args.get('keyword')
    topic_list = Topic.query.filter(
        Topic.title.like('%{keyword}%'.format(keyword=keyword))
    ).all()
    return render_template('topic_list.html', topic_list=topic_list,topic_tag= topic_tag,Tag=Tag)

# supprimer des données
@topic.route('/topic/remove', methods=['GET', 'POST'])
def remove():
    id = request.args.get('id')
    topic = Topic.query.filter(
        Topic.id == id
    ).first()
    db.session.delete(topic)
    db.session.commit()
    return redirect(url_for('topic.topic_list'))



# Afficher, mettre à jour, ajouter des données
@topic.route('/topic/edit', methods=['GET', 'POST'])
def edit():
    if request.method =='GET':
        id = request.args.get('id')
        option = request.args.get('option')
        topic = Topic.query.filter(
            Topic.id == id
        ).first()
        if option == 'detail':
            return render_template('topic_editor.html', topic=topic,Tag=Tag)
        else:
            return render_template('topic_editor.html', topic=topic,Tag=Tag,update=True)
    else:
        id = request.form.get('id')
        title = request.form.get('title')
        A = request.form.get('A')
        B = request.form.get('B')
        C = request.form.get('C')
        D = request.form.get('D')
        result = request.form.get('result')
        tag_names = request.form.getlist('tags')
        topic = Topic.query.filter(
            Topic.id == id
        ).first()
        if topic is None:
            topic = Topic(title=title, A=A, B=B, C=C, D=D, result=result)
            for tag_id in tag_names:
                tag = Tag.query.get(tag_id)  
                if tag is None:
                    continue
                topic.tags.append(tag)
            db.session.add(topic)
            db.session.commit()
        else:
            topic.title = title
            topic.A = A
            topic.B = B
            topic.C = C
            topic.D = D
            topic.result = result
            for tag_id in tag_names:
                tag = Tag.query.get(tag_id)  
                if tag is None:
                    continue
                topic.tags.append(tag)
            db.session.commit()
        return redirect(url_for("topic.topic_list"))

@topic.route('/topic/add_tag', methods=['GET', 'POST'])
def add_tag():
    if request.method == 'GET':
        return render_template('add_tag.html')
    name = request.form.get('name')
    tag = Tag(name=name)
    db.session.add(tag)
    db.session.commit()
    return redirect(url_for("topic.add_tag"))
@topic.route('/topic/question_ouvert', methods=['GET', 'POST'])
def question_ouvert():
    if request.method == 'GET':
        return render_template('question_ouvert.html')
    title = request.form.get('question_ouvert')
    topic = Topic(title=title)
    db.session.add(topic)
    db.session.commit()
    return redirect(url_for("topic.question_ouvert"))
@topic.route('/answers_ouvert',methods=['POST','GET'])
def answers_ouvert():
        if request.method == 'GET':
            return render_template('paper_student.html')
        answers=request.form.get('answers')
        with open('answers/a.txt', 'a') as file:
            file.write(answers + ' ')
        return 'Answers saved successfully!'

