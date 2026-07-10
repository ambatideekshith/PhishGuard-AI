from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()


class ScanHistory(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    url = db.Column(
        db.String(500)
    )

    result = db.Column(
        db.String(50)
    )

    date = db.Column(
        db.DateTime,
        default=db.func.now()
    )
