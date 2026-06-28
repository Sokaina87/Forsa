################################################################################
#  PROJECT        : Forsa Platform API                                         #
#                                                                              #
#  FILE           : models.py                                                  #
#                                                                              #
#  AUTHOR         : By Sokaina ER-RAMI                                         #
#                                                                              #
#  CREATED        : 2026-06-28                                                 #
#                                                                              #
################################################################################


from app import db
from datetime import datetime


class Opportunity(db.Model):
    
    __tablename__ = 'opportunities'
    
    # Primary key and basic fields
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    title = db.Column(db.String(200), nullable=False, index=True)
    description = db.Column(db.Text, nullable=False)
    type = db.Column(db.String(50), nullable=False, index=True)
    country = db.Column(db.String(100), nullable=False, index=True)
    deadline = db.Column(db.DateTime, nullable=False)
    is_fully_funded = db.Column(db.Boolean, default=False, nullable=False)
    
    # Audit fields for tracking
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    created_by = db.Column(db.String(100), nullable=True)
    
    def __init__(self, title, description, type, country, deadline, 
                 is_fully_funded=False, created_by=None):
        
        self.title = title
        self.description = description
        self.type = type
        self.country = country
        self.deadline = deadline
        self.is_fully_funded = is_fully_funded
        self.created_by = created_by
    
    def to_dict(self):
        
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'type': self.type,
            'country': self.country,
            'deadline': self.deadline.isoformat() if self.deadline else None,
            'is_fully_funded': self.is_fully_funded,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    def __repr__(self):
        
        return f'<Opportunity {self.id}: {self.title}>'
    
    @staticmethod
    def get_by_type(type_name):
        
        return Opportunity.query.filter_by(type=type_name).all()
    
    @staticmethod
    def get_by_country(country_name):
        
        return Opportunity.query.filter_by(country=country_name).all()
    
    @staticmethod
    def get_fully_funded():
        
        return Opportunity.query.filter_by(is_fully_funded=True).all()