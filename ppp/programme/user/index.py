import csv

from exts import db
from flask import Blueprint, request, Response, jsonify, render_template, url_for, redirect, session


user = Blueprint('user', __name__)


@user.route('/logout', methods=['GET', 'POST'])
def logout():
    session.clear()
    return redirect("/")

#login
@user.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')
    else:
        username = request.form.get('username')
        password = request.form.get('password')
        type = request.form.get('type')
        user = None
        file_name = ''
        if type == '老师':#teacher
            file_name = 'data/teacher.csv'
        else:
            file_name = 'data/student.csv'
        with open(file_name, encoding='utf-8-sig') as f:
            for row in csv.reader(f, skipinitialspace=True):
                if username == row[1] and password == row[2]:
                    user = row
        f.close()
        if user is not None:
            # reserver l'information du user
            session['user_id'] = user[0]
            session['is_login'] = True
            session['user_name'] = username
            if type == '老师':#teacher
                return render_template('admin.html')
            else:
                    return render_template('choose_password.html')
        else:
            return render_template('login.html', msg='Numéro de compte ou Mot de passe incorrect！')
    
# Le mot de passe initial est le numéro d'étudiant, 
# et les étudiants peuvent le changer après la première connexion

@user.route('/choose_password', methods=['GET', 'POST'])
def choose_password():
    if request.method == 'POST':
        if request.form.get('change_password') == 'true':
            return render_template('change_password.html')
        else:
            return "<script>let id = prompt('Enter the sequence code');location.href='/paper/student?id='+id</script>".format(id)  
    else:
        return render_template('choose_password.html')


# changer mot de passe
@user.route('/change_password', methods=['GET', 'POST'])
def change_password():
    if not session.get('is_login'):
        return redirect('/')
    if request.method == 'GET':
        return render_template('change_password.html')
    else:
        old_password = request.form.get('old_password')
        new_password = request.form.get('new_password')
        confirm_password = request.form.get('confirm_password')
        user_id = session.get('user_id')
        with open('data/student.csv', encoding='utf-8-sig', mode='r+') as f:
            reader = csv.reader(f, skipinitialspace=True)
            rows = [row for row in reader]
            for i in range(len(rows)):
                if rows[i][0] == user_id and rows[i][2] == old_password:
                    if new_password == confirm_password:
                        rows[i][2] = new_password
                        # récrit le fichier csv
                        f.seek(0)
                        writer = csv.writer(f, skipinitialspace=True)
                        writer.writerows(rows)
                        f.truncate()
                        return redirect('/')
                    else:
                        return render_template('change_password.html', msg='Les deux mots de passe saisis ne correspondent pas！')
        f.close()
        return render_template('change_password.html', msg='L’ancien mot de passe incorrect！')


            