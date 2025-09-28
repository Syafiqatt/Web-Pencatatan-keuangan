# app/forms.py

from flask_wtf import FlaskForm
from wtforms import (
    DecimalField,
    SelectField,
    StringField,
    DateField,
    IntegerField,
    SubmitField
)
from wtforms.validators import DataRequired, NumberRange, InputRequired


class TransactionForm(FlaskForm):
    amount = DecimalField(
        'Jumlah (Rp)',
        places=2,
        validators=[
            DataRequired(message="Jumlah harus diisi."),
            NumberRange(min=0.01, message="Jumlah harus lebih besar dari 0.")
        ]
    )
    type = SelectField(
        'Tipe',
        choices=[('income', 'Pemasukan'), ('expense', 'Pengeluaran')],
        validators=[DataRequired(message="Pilih tipe transaksi.")]
    )
    category = StringField(
        'Kategori',
        validators=[DataRequired(message="Kategori harus diisi.")]
    )
    date = DateField(
        'Tanggal',
        format='%Y-%m-%d',
        validators=[DataRequired(message="Tanggal harus diisi.")]
    )
    submit = SubmitField('Simpan')


class BudgetForm(FlaskForm):
    category = StringField(
        'Kategori',
        validators=[DataRequired(message="Kategori harus diisi.")]
    )
    limit_amount = DecimalField(
        'Batas Anggaran (Rp)',
        places=2,
        validators=[
            DataRequired(message="Batas anggaran harus diisi."),
            NumberRange(min=0.01, message="Batas harus lebih besar dari 0.")
        ]
    )
    period_start = DateField(
        'Mulai (YYYY-MM-DD)',
        format='%Y-%m-%d',
        validators=[DataRequired(message="Tanggal mulai harus diisi.")]
    )
    period_end = DateField(
        'Selesai (YYYY-MM-DD)',
        format='%Y-%m-%d',
        validators=[DataRequired(message="Tanggal selesai harus diisi.")]
    )
    submit = SubmitField('Simpan')


class BillForm(FlaskForm):
    name = StringField(
        'Nama Tagihan',
        validators=[DataRequired(message="Nama tagihan harus diisi.")]
    )
    amount = DecimalField(
        'Jumlah (Rp)',
        places=2,
        validators=[
            DataRequired(message="Jumlah harus diisi."),
            NumberRange(min=0.01, message="Jumlah harus lebih besar dari 0.")
        ]
    )
    due_date = DateField(
        'Tanggal Jatuh Tempo (YYYY-MM-DD)',
        format='%Y-%m-%d',
        validators=[DataRequired(message="Tanggal jatuh tempo harus diisi.")]
    )
    remind_before_days = IntegerField(
        'Ingatkan Sebelum (hari)',
        validators=[
            InputRequired(message="Masukan jumlah hari pengingat."),
            NumberRange(min=0, message="Minimal 0 hari.")
        ]
    )
    submit = SubmitField('Simpan')
