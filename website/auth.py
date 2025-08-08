#for homepage (excluding loging page - login needs authentication so it goes into auth.py)
from flask import Blueprint, render_template, request, flash, redirect, url_for
#blueprint has the routes / urls inside of it..
from .models import User
from werkzeug.security import generate_password_hash, check_password_hash #not never store passwords literally
from . import db
from flask_login import login_user, login_required, logout_user, current_user

auth = Blueprint('auth',__name__) #choose a name for the variable -auth=..- (here it is same as the file but that is not necessary - same for the blueprint inside the parentheses)

@auth.route('/login', methods=['GET', 'POST'])
def login():#doesnt have to match above "/login"..
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        user = User.query.filter_by(email=email).first()
        if user:
            if check_password_hash(user.password, password):
                flash('Logged in successfully!', category='success')
                login_user(user, remember=True)
                return redirect(url_for('views.home'))
            else:
                flash('Incorrect Password.', category='error')
        else:
            flash('Email does not exist', category='error')

    return render_template("login.html", user=current_user)

@auth.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))

@auth.route('/sign-up', methods=['GET', 'POST'])
def sign_up():
    if request.method == 'POST':
        email = request.form.get('email')
        first_name = request.form.get('firstName')
        password1 = request.form.get('password1')
        password2 = request.form.get('password2')

        user = User.query.filter_by(email=email).first()
        if user:
            flash('Email already exists.')

        if len(email) < 4:
            flash('Email must be more than 4 characters.', category='error')
        elif len(first_name) <2:
            flash('First name must be more than 1 character.', category='error')
        elif password1 != password2:
            flash('Passwords in both fields must match.', category='error')
        elif len(password1) <7:
            flash('Password must be at least 7 characters.', category='error')
        else:
            new_user = User(email=email, first_name=first_name, password=generate_password_hash(password1, method='pbkdf2:sha256'))
            db.session.add(new_user)
            db.session.commit()
            login_user(user, remember=True)
            
            flash('Account created successfully!', category='success')
            return redirect(url_for('views.home'))


    return render_template("sign_up.html", user=current_user)
