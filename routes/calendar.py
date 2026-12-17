from flask import Blueprint, jsonify
from models import Training

calendar_bp = Blueprint('calendar', __name__, url_prefix='/calendar')


# カレンダー用データ取得
@calendar_bp.route('/events')
def calendar_events():
    trainings = Training.select()

    events = []

    for training in trainings:
        events.append({
            'title': f'{training.body_part.name} {training.duration.hours}時間',
            'start': training.training_date.strftime('%Y-%m-%d'),
            'allDay': True
        })

    return jsonify(events)