from flask import Blueprint, render_template, redirect, url_for, flash
from app import db
from app.models import Transaction, Budget, Bill
from app.forms import TransactionForm, BudgetForm, BillForm
from datetime import datetime, date, timedelta

bp = Blueprint('main', __name__)

@bp.route('/', methods=['GET', 'POST'])
def dashboard():
    form = TransactionForm()
    if form.validate_on_submit():
        tx = Transaction(
            amount   = float(form.amount.data),
            type     = form.type.data,
            category = form.category.data,
            date     = form.date.data or datetime.utcnow()
        )
        db.session.add(tx)
        db.session.commit()
        return redirect(url_for('main.dashboard'))

    txs = Transaction.query.order_by(Transaction.date.desc()).all()
    total_income  = sum(t.amount for t in txs if t.type == 'income')
    total_expense = sum(t.amount for t in txs if t.type == 'expense')
    balance       = total_income - total_expense

    chart_data = [
        {'category': t.category, 'amount': t.amount, 'type': t.type}
        for t in txs
    ]

    today = date.today()
    upcoming = [
        b for b in Bill.query.order_by(Bill.due_date.asc()).all()
        if (b.due_date - timedelta(days=b.remind_before_days)) <= today <= b.due_date
    ]

    active = Budget.query.filter(
        Budget.period_start <= today,
        Budget.period_end   >= today
    ).order_by(Budget.category).all()
    budgets_info = []
    for b in active:
        spent = db.session.query(
            db.func.coalesce(db.func.sum(Transaction.amount), 0)
        ).filter(
            Transaction.type=='expense',
            Transaction.category==b.category,
            Transaction.date>=b.period_start,
            Transaction.date<=b.period_end
        ).scalar()
        pct = round((spent / b.limit_amount * 100), 1) if b.limit_amount > 0 else 0
        budgets_info.append({
            'category':  b.category,
            'limit':     b.limit_amount,
            'spent':     spent,
            'remaining': b.limit_amount - spent,
            'percent':   pct
        })

    # Ambil kategori unik dari data transaksi expense
    category_choices = sorted(list({t.category for t in txs if t.type == 'expense'}))

    return render_template(
        'dashboard.html',
        form             = form,
        transactions     = txs,
        income           = total_income,
        expense          = total_expense,
        balance          = balance,
        upcoming         = upcoming,
        budgets_info     = budgets_info,
        chart_data       = chart_data,
        category_choices = category_choices
    )


@bp.route('/budgets', methods=['GET', 'POST'])
def budgets():
    form = BudgetForm()
    if form.validate_on_submit():
        b = Budget(
            category     = form.category.data,
            limit_amount = float(form.limit_amount.data),
            period_start = form.period_start.data,
            period_end   = form.period_end.data
        )
        db.session.add(b)
        db.session.commit()
        flash(f"Anggaran untuk '{b.category}' disimpan.", 'success')
        return redirect(url_for('main.budgets'))

    all_budgets = Budget.query.order_by(Budget.period_start.desc()).all()
    return render_template(
        'budgets.html',
        form    = form,
        budgets = all_budgets
    )


@bp.route('/budget/delete/<int:budget_id>', methods=['POST'])
def delete_budget(budget_id):
    b = Budget.query.get_or_404(budget_id)
    db.session.delete(b)
    db.session.commit()
    flash(f"Anggaran '{b.category}' dihapus.", 'info')
    return redirect(url_for('main.budgets'))


@bp.route('/bills', methods=['GET', 'POST'])
def bills():
    form = BillForm()
    if form.validate_on_submit():
        b = Bill(
            name               = form.name.data,
            amount             = float(form.amount.data),
            due_date           = form.due_date.data,
            remind_before_days = form.remind_before_days.data
        )
        db.session.add(b)
        db.session.commit()
        flash(f"Tagihan '{b.name}' disimpan.", 'success')
        return redirect(url_for('main.bills'))

    all_bills = Bill.query.order_by(Bill.due_date.asc()).all()
    return render_template(
        'bills.html',
        form  = form,
        bills = all_bills
    )


@bp.route('/bill/delete/<int:bill_id>', methods=['POST'])
def delete_bill(bill_id):
    b = Bill.query.get_or_404(bill_id)
    db.session.delete(b)
    db.session.commit()
    flash(f"Tagihan '{b.name}' dihapus.", 'info')
    return redirect(url_for('main.bills'))
