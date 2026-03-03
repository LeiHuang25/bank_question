from exts import db


# class réponse
class Paper(db.Model):
    __tablename__ = 'paper'
    id = db.Column(db.String(255),primary_key=True)
    topic_ids = db.Column(db.String(255))
    open_flag = db.Column(db.String(255))




