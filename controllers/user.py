from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from models import db
from models.quiz import Quiz, Question, Score  # Added Score to the import
from models.user import User
from models.subject import Subject, Chapter

user = Blueprint('user', __name__)

@user.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
        
    current_user = User.query.get(session['user_id'])
    subjects = Subject.query.all()
    available_quizzes = Quiz.query.all()
    
    # Modified query to return Score and Quiz objects
    user_scores = db.session.query(Score, Quiz).join(
        Quiz, Score.quiz_id == Quiz.id
    ).filter(Score.user_id == current_user.id).all()
    
    return render_template('user/dashboard.html',
                         name=current_user.name,
                         subjects=subjects,
                         available_quizzes=available_quizzes,
                         user_scores=user_scores)

@user.route('/profile', methods=['GET', 'POST'])
def profile():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
        
    user = User.query.get(session['user_id'])
    if request.method == 'POST':
        try:
            user.name = request.form.get('name')
            user.classes = request.form.get('classes')
            db.session.commit()
            flash('Profile updated successfully!', 'success')
        except Exception as e:
            db.session.rollback()
            flash('Error updating profile!', 'error')
    return render_template('user/profile.html', user=user)

@user.route('/my-quizzes')
def my_quizzes():
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
        
    user = User.query.get(session['user_id'])
    completed_quizzes = db.session.query(Quiz, Score).join(Score).filter(
        Score.user_id == user.id
    ).all()
    return render_template('user/my_quizzes.html', 
                         completed_quizzes=completed_quizzes)

@user.route('/take-quiz/<int:quiz_id>', methods=['GET', 'POST'])
def take_quiz(quiz_id):
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
        
    quiz = Quiz.query.get_or_404(quiz_id)
    if request.method == 'POST':
        score = 0
        total_questions = len(quiz.questions)
        
        for question in quiz.questions:
            user_answer = request.form.get(f'question_{question.id}')
            if user_answer and int(user_answer) == question.correct_answer:
                score += 1
                
        try:
            new_score = Score(
                user_id=session['user_id'],
                quiz_id=quiz_id,
                score=score,
                total_questions=total_questions
            )
            db.session.add(new_score)
            db.session.commit()
            flash('Quiz completed successfully!', 'success')
            return redirect(url_for('user.my_quizzes'))
        except Exception as e:
            db.session.rollback()
            flash('Error submitting quiz!', 'error')
            
    return render_template('user/take_quiz.html', quiz=quiz)
