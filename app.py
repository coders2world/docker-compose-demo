from flask import Flask
import redis
import os

# Flask Configuration
app = Flask(__name__)
app.config['DEBUG'] = os.environ.get('FLASK_ENV') == 'development'
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key')

# Redis Connection
r = redis.Redis(
    host=os.environ.get('REDIS_HOST', 'redis'),
    port=int(os.environ.get('REDIS_PORT', 6379)),
    decode_responses=True
)

# Routes
@app.route('/')
def index():
    count = r.incr('hits')
    return f'Hello! This page has been visited {count} times.'

@app.route('/health')
def health():
    return {'status': 'ok'}, 200

# Entry Point
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=app.config['DEBUG'])
