from flask import Blueprint, render_template, request, redirect, url_for, flash
from models import db
from models.subject import Subject, Chapter
from models.quiz import Quiz
from models.user import User

admin = Blueprint('admin', __name__)

@admin.route('/dashboard')
def dashboard():
    total_users = User.query.filter(User.email != 'admin@gmail.com').count()
    total_quizzes = Quiz.query.count()
    total_subjects = Subject.query.count()
    return render_template('admin/dashboard.html',
                         total_users=total_users,
                         total_quizzes=total_quizzes,
                         total_subjects=total_subjects)

@admin.route('/subjects', methods=['GET', 'POST'])
def manage_subjects():
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description')
        try:
            subject = Subject(name=name, description=description)
            db.session.add(subject)
            db.session.commit()
            flash('Subject added successfully!', 'success')
        except Exception as e:
            db.session.rollback()
            flash('Error adding subject!', 'error')
        return redirect(url_for('admin.manage_subjects'))
    subjects = Subject.query.all()
    return render_template('admin/subjects.html', subjects=subjects)

@admin.route('/subject/<int:subject_id>/delete')
def delete_subject(subject_id):
    subject = Subject.query.get_or_404(subject_id)
    try:
        db.session.delete(subject)
        db.session.commit()
        flash('Subject deleted successfully!', 'success')
    except:
        db.session.rollback()
        flash('Error deleting subject!', 'error')
    return redirect(url_for('admin.manage_subjects'))

@admin.route('/subject/<int:subject_id>/chapters', methods=['GET', 'POST'])
def manage_chapters(subject_id):
    subject = Subject.query.get_or_404(subject_id)
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description')
        try:
            chapter = Chapter(
                name=name,
                description=description,
                subject_id=subject_id
            )
            db.session.add(chapter)
            db.session.commit()
            flash('Chapter added successfully!', 'success')
        except Exception as e:
            db.session.rollback()
            flash('Error adding chapter!', 'error')
        return redirect(url_for('admin.manage_chapters', subject_id=subject_id))
    return render_template('admin/chapters.html', subject=subject)

@admin.route('/chapter/<int:chapter_id>/delete')
def delete_chapter(chapter_id):
    chapter = Chapter.query.get_or_404(chapter_id)
    subject_id = chapter.subject_id
    try:
        db.session.delete(chapter)
        db.session.commit()
        flash('Chapter deleted successfully!', 'success')
    except:
        db.session.rollback()
        flash('Error deleting chapter!', 'error')
    return redirect(url_for('admin.manage_chapters', subject_id=subject_id))

@admin.route('/quizzes', methods=['GET', 'POST'])
def manage_quizzes():
    if request.method == 'POST':
        title = request.form.get('title')
        chapter_id = request.form.get('chapter_id')
        duration = request.form.get('duration')
        try:
            quiz = Quiz(
                title=title,
                chapter_id=chapter_id,
                duration=duration
            )
            db.session.add(quiz)
            db.session.commit()
            flash('Quiz created successfully!', 'success')
            return redirect(url_for('admin.add_questions', quiz_id=quiz.id))
        except Exception as e:
            db.session.rollback()
            flash('Error creating quiz!', 'error')
    chapters = Chapter.query.all()
    quizzes = Quiz.query.all()
    return render_template('admin/quizzes.html', 
                         quizzes=quizzes,
                         chapters=chapters)

@admin.route('/users')
def manage_users():
    users = User.query.filter(User.email != 'admin@gmail.com').all()
    return render_template('admin/users.html', users=users)
