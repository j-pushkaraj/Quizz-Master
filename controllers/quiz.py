from datetime import datetime
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from models import db
from models.quiz import Quiz, Question, Score
from models.subject import Chapter

quizz = Blueprint('quizz', __name__)

# ... Other routes remain the same

@quizz.route('/take/<int:quiz_id>', methods=['GET', 'POST'])
def take_quiz(quiz_id):
    if 'user_id' not in session:
        return redirect(url_for('auth.login'))
        
    quiz = Quiz.query.get_or_404(quiz_id)
    
    if request.method == 'POST':
        # Check if time limit exceeded
        start_time = datetime.fromisoformat(request.form.get('start_time'))
        time_taken = (datetime.now() - start_time).total_seconds() / 60
        
        if time_taken > quiz.duration:
            flash('Time limit exceeded!', 'error')
            return redirect(url_for('user.dashboard'))
            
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
            return redirect(url_for('user.dashboard'))
        except Exception as e:
            db.session.rollback()
            flash('Error submitting quiz!', 'error')
    
    # For GET request, set start time
    start_time = datetime.now().isoformat()
    time_remaining = quiz.duration
    
    return render_template('quiz/take.html', quiz=quiz, start_time=start_time, time_remaining=time_remaining)
