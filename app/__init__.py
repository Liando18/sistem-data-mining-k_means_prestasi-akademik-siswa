import os
from flask import Flask, session
from flask_session import Session
from app.database import db
from app.routes.dashboardRoute import dashboard_bp
from app.routes.authRoute import auth_bp

def create_app():
    app = Flask(
        __name__,
        static_folder=os.path.abspath('static'),
        static_url_path='/static'
    )
    
    app.config.from_object('config.DevelopmentConfig')
    app.secret_key = app.config['SECRET_KEY']
    
    app.config['SESSION_TYPE'] = 'filesystem'
    app.config['SESSION_PERMANENT'] = True
    app.config['PERMANENT_SESSION_LIFETIME'] = 3600
    app.config['SESSION_COOKIE_SECURE'] = False
    app.config['SESSION_COOKIE_HTTPONLY'] = True
    app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'
    
    Session(app)
    
    @app.context_processor
    def inject_user():
        return {
            "session_user": session.get("user")
        }
    
    db.init_app(app)
    
    with app.app_context():
        try:
            db.create_all()
            print("✅ Database tables created successfully.")
        except Exception as e:
            print(f"❌ Error creating database tables: {e}")
    
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(auth_bp)
    
    return app