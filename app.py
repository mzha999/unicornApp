import os
import psycopg2
from fastapi import FastAPI

app = FastAPI()

def get_db_connection():
    """Get PostgreSQL database connection"""
    try:
        conn = psycopg2.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            database=os.getenv('DB_NAME', 'postgres'),
            user=os.getenv('DB_USER', 'postgres'),
            password=os.getenv('DB_PASSWORD', 'password'),
            port=os.getenv('DB_PORT', '5432')
        )
        return conn
    except Exception as e:
        return None

@app.get('/health')
def health_check():
    """Health check endpoint"""
    try:
        conn = get_db_connection()
        if conn:
            conn.close()
            return {
                'status': 'healthy',
                'database': 'connected',
                'source': 'github-uvicorn'
            }
        else:
            return {
                'status': 'unhealthy',
                'database': 'disconnected'
            }
    except Exception as e:
        return {
            'status': 'unhealthy',
            'error': str(e)
        }

@app.get('/')
def home():
    """Home endpoint"""
    return {
        'message': 'FastAPI with Uvicorn from GitHub',
        'status': 'running',
        'source': 'github-uvicorn'
    }

@app.get('/db-test')
def db_test():
    """Test database connection and query"""
    try:
        conn = get_db_connection()
        if not conn:
            return {'error': 'Database connection failed'}
        
        cur = conn.cursor()
        cur.execute('SELECT version();')
        version = cur.fetchone()
        cur.close()
        conn.close()
        
        return {
            'database': 'PostgreSQL',
            'version': version[0] if version else 'Unknown',
            'source': 'github-uvicorn'
        }
    except Exception as e:
        return {'error': str(e)}