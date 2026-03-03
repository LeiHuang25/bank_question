from exts import db
from tag.model import Tag



topic_tag = db.Table('topic_tag',
        db.Column('topic_id',db.Integer,db.ForeignKey('topic.id'),primary_key=True),
        db.Column('tag_id',db.Integer,db.ForeignKey('tag.id'),primary_key=True)
)


# le class de la bdd des questions
class Topic(db.Model):

    __tablename__ = 'topic'
    id = db.Column(db.Integer, autoincrement=True, primary_key=True)
    title = db.Column(db.String(255))
    A = db.Column(db.String(255))
    B = db.Column(db.String(255))
    C = db.Column(db.String(255))
    D = db.Column(db.String(255))
    result = db.Column(db.String(255))
    tags = db.relationship(Tag,secondary=topic_tag,backref=db.backref('topics'))
    def to_dict(self):
        return vars(self)
 
    


