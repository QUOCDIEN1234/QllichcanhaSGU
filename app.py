import json
import sqlite3
from datetime import datetime, timedelta
from pathlib import Path
from flask import Flask, render_template, request, jsonify
from vi_nlp import IntentClassifier, VietnameseNLP

# Initialize Flask app
app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False

# Initialize NLP
classifier = IntentClassifier()
if not classifier.load():
    print("Training classifier...")
    classifier.train("./Dataset/Schedule_Data.csv")

nlp = VietnameseNLP(classifier)

# Database setup
DB_PATH = "schedules.db"

def init_db():
    """Initialize SQLite database"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS schedules (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            date TEXT,
            time TEXT,
            location TEXT,
            intent_category TEXT,
            participants TEXT,
            reminder_time TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status TEXT DEFAULT 'active'
        )
    ''')
    conn.commit()
    conn.close()

def get_schedules(status='active'):
    """Get all schedules"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute('SELECT * FROM schedules WHERE status = ? ORDER BY date, time', (status,))
    schedules = [dict(row) for row in c.fetchall()]
    conn.close()
    return schedules

def add_schedule(title, description, date, time, location, intent, participants, reminder):
    """Add new schedule"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        INSERT INTO schedules 
        (title, description, date, time, location, intent_category, participants, reminder_time)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', (title, description, date, time, location, intent, 
          json.dumps(participants), reminder))
    conn.commit()
    schedule_id = c.lastrowid
    conn.close()
    return schedule_id

def update_schedule(schedule_id, **kwargs):
    """Update schedule"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    allowed_fields = ['title', 'description', 'date', 'time', 'location', 'intent_category', 'status']
    updates = {k: v for k, v in kwargs.items() if k in allowed_fields}
    
    if updates:
        set_clause = ', '.join([f'{k} = ?' for k in updates.keys()])
        values = list(updates.values()) + [schedule_id]
        c.execute(f'UPDATE schedules SET {set_clause} WHERE id = ?', values)
        conn.commit()
    
    conn.close()

def delete_schedule(schedule_id):
    """Delete schedule (soft delete)"""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('UPDATE schedules SET status = ? WHERE id = ?', ('deleted', schedule_id))
    conn.commit()
    conn.close()

# Routes
@app.route('/')
def index():
    """Main page"""
    schedules = get_schedules('active')
    return render_template('index.html', schedules=schedules)

@app.route('/api/schedules', methods=['GET', 'POST'])
def api_schedules():
    """API for schedules"""
    if request.method == 'GET':
        schedules = get_schedules('active')
        return jsonify(schedules)
    
    elif request.method == 'POST':
        data = request.get_json()
        schedule_id = add_schedule(
            title=data.get('title'),
            description=data.get('description'),
            date=data.get('date'),
            time=data.get('time'),
            location=data.get('location'),
            intent=data.get('intent'),
            participants=data.get('participants', []),
            reminder=data.get('reminder_time')
        )
        return jsonify({'id': schedule_id, 'message': 'Schedule created'})

@app.route('/api/schedules/<int:schedule_id>', methods=['GET', 'PUT', 'DELETE'])
def api_schedule(schedule_id):
    """API for single schedule"""
    if request.method == 'GET':
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        c = conn.cursor()
        c.execute('SELECT * FROM schedules WHERE id = ?', (schedule_id,))
        schedule = c.fetchone()
        conn.close()
        if schedule:
            return jsonify(dict(schedule))
        return jsonify({'error': 'Not found'}), 404
    
    elif request.method == 'PUT':
        data = request.get_json()
        update_schedule(schedule_id, **data)
        return jsonify({'message': 'Schedule updated'})
    
    elif request.method == 'DELETE':
        delete_schedule(schedule_id)
        return jsonify({'message': 'Schedule deleted'})

@app.route('/api/parse', methods=['POST'])
def api_parse():
    """Parse Vietnamese text into schedule"""
    try:
        data = request.get_json()
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
        
        result = nlp.parse(text)
        
        # Convert for JSON response - ensure all values are JSON serializable
        intent_proba = {}
        if result.get('intent_proba'):
            intent_proba = {k: float(v) for k, v in result.get('intent_proba', {}).items()}
        
        response = {
            'original_text': result['original_text'],
            'intent': str(result['intent']) if result['intent'] else None,
            'intent_proba': intent_proba,
            'time': result['time'],
            'location': result['location'],
            'date_context': result['date_context'],
            'participants': result['participants'],
            'notes': result['notes'],
        }
        
        return jsonify(response)
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({'error': f'Parse error: {str(e)}'}), 500

@app.route('/api/suggestions', methods=['POST'])
def api_suggestions():
    """Get schedule suggestions from parsed text"""
    try:
        data = request.get_json()
        text = data.get('text', '')
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
        
        parsed = nlp.parse(text)
        
        # Build suggestions - ensure all values are JSON serializable
        suggestions = {
            'title': text[:100],  # First 100 chars as title
            'intent': str(parsed['intent']) if parsed['intent'] else None,
            'location': parsed['location'][0] if parsed['location'] else '',
            'participants': parsed['participants'],
            'reminder_time': parsed['notes'],
            'time': int(parsed['time'][0]['hour']) if parsed['time'] and parsed['time'][0].get('hour') else None,
            'date_context': list(parsed['date_context'].keys()),
        }
        
        return jsonify(suggestions)
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({'error': f'Suggestion error: {str(e)}'}), 500

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Server error'}), 500

if __name__ == '__main__':
    init_db()
    print("Starting Calendar App Server...")
    app.run(debug=True, port=5000)
