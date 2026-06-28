################################################################################
#  PROJECT        : Forsa Platform API                                         #
#                                                                              #
#  FILE           : utils.py                                                   #
#                                                                              #
#  AUTHOR         : By Sokaina ER-RAMI                                         #
#                                                                              #
#  CREATED        : 2026-06-28                                                 #
#                                                                              #
################################################################################


import re
from datetime import datetime


def validate_email(email):
   
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def format_date(date_string):
    
    try:
        date_obj = datetime.strptime(date_string, '%Y-%m-%d')
        return date_obj.strftime('%d/%m/%Y')
    except ValueError:
        return date_string


def slugify(text):
    
    text = text.lower()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[-\s]+', '-', text)
    return text.strip('-_')


def validate_opportunity_data(data):
    
    required_fields = ['title', 'description', 'type', 'country', 'deadline']
    
    missing_fields = [field for field in required_fields if field not in data]
    
    if missing_fields:
        return False, f'Missing fields: {", ".join(missing_fields)}'
    
    if len(data['title']) < 3:
        return False, 'Title must contain at least 3 characters'
    
    if len(data['description']) < 10:
        return False, 'Description must contain at least 10 characters'
    
    try:
        datetime.strptime(data['deadline'], '%Y-%m-%d')
    except ValueError:
        return False, 'Invalid date format. Use YYYY-MM-DD'
    
    return True, 'Valid data'


def generate_id():
    
    from random import randint
    return randint(1000, 9999)