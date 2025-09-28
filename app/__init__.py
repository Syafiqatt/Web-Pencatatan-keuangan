from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_wtf import CSRFProtect
from flask_apscheduler import APScheduler
from config import Config

db = SQLAlchemy()
migrate = Migrate()
csrf = CSRFProtect()
apscheduler = APScheduler()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)

    from app.scheduler import remind_bills
    apscheduler.init_app(app)
    apscheduler.add_job(
        id='daily_bill_reminder',
        func=remind_bills,
        trigger='cron',
        hour=9, minute=0
    )
    apscheduler.start()

    from app.routes import bp as main_bp
    app.register_blueprint(main_bp)

    return app
