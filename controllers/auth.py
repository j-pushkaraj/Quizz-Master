from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from models import db
from models.user import User

auth = Blueprint('auth', __name__)

@auth.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Check for admin login
        if email == "admin@gmail.com" and password == "admin@12345":
            session['user_id'] = 'admin'
            session['is_admin'] = True
            return redirect(url_for('admin.dashboard'))
            
        # Check for user login
        user = User.query.filter_by(email=email).first()
        if user and user.password == password:
            session['user_id'] = user.id
            session['is_admin'] = False
            return redirect(url_for('user.dashboard'))
        else:
            flash('Invalid email or password', 'error')
            
    return render_template('auth/login.html')

@auth.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        # Check if email already exists
        email = request.form.get('email')
        if User.query.filter_by(email=email).first():
            flash('Email already registered', 'error')
            return redirect(url_for('auth.signup'))
            
        try:
            user = User(
                name=request.form.get('name'),
                email=email,
                password=request.form.get('password'),
                classes=request.form.get('class')
            )
            db.session.add(user)
            db.session.commit()
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('auth.login'))
        except Exception as e:
            db.session.rollback()
            flash('Error creating user. Please try again.', 'error')
            return redirect(url_for('auth.signup'))
            
    return render_template('auth/signup.html')

@auth.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('auth.login'))
