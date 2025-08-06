import os
import pandas as pd
from flask import Flask, render_template, request, redirect, url_for
from models import db, UserEvent

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['UPLOAD_FOLDER'] = 'uploads'
db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        file = request.files['file']
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(filepath)

        df = pd.read_csv(filepath)
        for _, row in df.iterrows():
            event = UserEvent(
                user_id=row['user_id'],
                action=row['action'],
                timestamp=row['timestamp']
            )
            db.session.add(event)
        db.session.commit()
        return redirect(url_for('report'))
    return render_template('upload.html')

@app.route('/report')
def report():
    events = UserEvent.query.all()
    total = len(events)
    top_users = db.session.query(
        UserEvent.user_id,
        db.func.count(UserEvent.user_id).label('count')
    ).group_by(UserEvent.user_id).order_by(db.desc('count')).limit(5).all()

    return render_template('report.html', total=total, top_users=top_users)

if __name__ == '__main__':
    app.run(debug=True) 