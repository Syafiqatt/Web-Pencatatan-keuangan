from app import db
from datetime import datetime

class Transaction(db.Model):
    id       = db.Column(db.Integer, primary_key=True)
    amount   = db.Column(db.Float,   nullable=False)
    type     = db.Column(db.String(10), nullable=False)  # 'income' | 'expense'
    category = db.Column(db.String(50), nullable=False)
    date     = db.Column(db.Date,     nullable=False, default=datetime.utcnow)

    def __repr__(self):
        return f"<Transaction {self.id} {self.type} {self.amount}>"

class Budget(db.Model):
    id           = db.Column(db.Integer, primary_key=True)
    category     = db.Column(db.String(50), nullable=False)
    limit_amount = db.Column(db.Float,   nullable=False)
    period_start = db.Column(db.Date,    nullable=False)
    period_end   = db.Column(db.Date,    nullable=False)

    def __repr__(self):
        return f"<Budget {self.id} {self.category} {self.limit_amount}>"

class Bill(db.Model):
    id                 = db.Column(db.Integer, primary_key=True)
    name               = db.Column(db.String(100), nullable=False)
    amount             = db.Column(db.Float,         nullable=False)
    due_date           = db.Column(db.Date,          nullable=False)
    remind_before_days = db.Column(db.Integer,       nullable=False, default=1)

    def __repr__(self):
        return f"<Bill {self.id} {self.name} due {self.due_date}>"
