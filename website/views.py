#for homepage (excluding loging page - login needs authentication so it goes into auth.py)
from flask import Blueprint, render_template, request, flash, jsonify # Import Blueprint for routing and import render_template to render HTML templates
#blueprint define the route / urls inside of it.. can be used to/in separate files e.g. auth
import json
views = Blueprint('views',__name__) #choose a name for the variable -views=..- (here it is same as the file but that is not necessary - same for the blueprint inside the parentheses)
from flask_login import  login_required, current_user
from .models import Note
from . import db


@views.route('/', methods=['GET', 'POST'])# decorator adds the "/" at the end of the url
@login_required
def home():#when "/" is added: it takes you to the homepage of the website
    if request.method == 'POST':
        note = request.form.get('note')

        if len(note) < 1:
            flash('No text added.', category='error')
        else:
            new_note = Note(data=note, user_id=current_user.id)
            db.session.add(new_note)
            db.session.commit()
            flash('Note added!', category='success')

    return render_template("home.html", user=current_user) #This is HTML being returned from a Flask route.

@views.route('/delete-note', methods=['POST'])
def delete_note():
    note= json.loads(request.data)
    noteId = note['noteId']
    note = Note.query.get(noteId)

    if note:
        if note.user_id == current_user.id:
            db.session.delete(note)
            db.session.commit()
    return jsonify({})