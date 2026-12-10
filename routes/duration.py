from flask import Blueprint, render_template, request, redirect, url_for
from models import Duration

duration_bp = Blueprint('duration', __name__, url_prefix='/durations')


@duration_bp.route('/')
def list():
    durations = Duration.select()
    return render_template('duration_list.html', title='時間一覧', items=durations)


# ★あなたの担当
@duration_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        hours = request.form['hours']
        Duration.create(hours=hours)
        return redirect(url_for('duration.list'))
    
    return render_template('duration_add.html')


@duration_bp.route('/edit/<int:duration_id>', methods=['GET', 'POST'])
def edit(duration_id):
    duration = Duration.get_or_none(Duration.id == duration_id)
    if not duration:
        return redirect(url_for('duration.list'))

    if request.method == 'POST':
        duration.hours = request.form['hours']
        duration.save()
        return redirect(url_for('duration.list'))

    return render_template('duration_edit.html', duration=duration)