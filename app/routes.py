################################################################################
#  PROJECT        : Forsa Platform API                                         #
#                                                                              #
#  FILE           : routes.py                                                  #
#                                                                              #
#  AUTHOR         : By Sokaina ER-RAMI                                         #
#                                                                              #
#  CREATED        : 2026-06-28                                                 #
#                                                                              #
################################################################################


from flask import request, jsonify
from app import app, db
from app.models import Opportunity
from app.schemas import opportunity_schema, opportunities_schema
from datetime import datetime


@app.route('/')
def home():
    
    return jsonify({
        'message': 'Welcome to the Opportunities Management API',
        'version': '1.0',
        'author': 'Sokaina',
        'endpoints': [
            {'method': 'GET', 'path': '/opportunities', 'description': 'List all opportunities'},
            {'method': 'GET', 'path': '/opportunities/<id>', 'description': 'Get an opportunity by ID'},
            {'method': 'POST', 'path': '/opportunities', 'description': 'Create a new opportunity'},
            {'method': 'PUT', 'path': '/opportunities/<id>', 'description': 'Update an opportunity'},
            {'method': 'DELETE', 'path': '/opportunities/<id>', 'description': 'Delete an opportunity'},
            {'method': 'GET', 'path': '/opportunities/type/<type>', 'description': 'Filter opportunities by type'},
            {'method': 'GET', 'path': '/opportunities/country/<country>', 'description': 'Filter opportunities by country'},
            {'method': 'GET', 'path': '/opportunities/funded', 'description': 'Get fully funded opportunities'},
            {'method': 'GET', 'path': '/opportunities/search', 'description': 'Search opportunities by keyword'}
        ]
    })


@app.route('/opportunities', methods=['POST'])
def create_opportunity():
    
    try:
        # Parse and validate incoming data
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Validate with schema
        validated_data = opportunity_schema.load(data)
        
        # Create the opportunity
        new_opportunity = Opportunity(
            title=validated_data['title'],
            description=validated_data['description'],
            type=validated_data['type'],
            country=validated_data['country'],
            deadline=validated_data['deadline'],
            is_fully_funded=validated_data.get('is_fully_funded', False)
        )
        
        db.session.add(new_opportunity)
        db.session.commit()
        
        return opportunity_schema.jsonify(new_opportunity), 201
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400


@app.route('/opportunities', methods=['GET'])
def get_opportunities():
    
    try:
        # Get filter parameters
        type_filter = request.args.get('type')
        country_filter = request.args.get('country')
        funded_filter = request.args.get('funded', 'false').lower() == 'true'
        
        # Build the query
        query = Opportunity.query
        
        if type_filter:
            query = query.filter_by(type=type_filter)
        
        if country_filter:
            query = query.filter_by(country=country_filter)
        
        if funded_filter:
            query = query.filter_by(is_fully_funded=True)
        
        # Execute the query
        opportunities = query.all()
        return opportunities_schema.jsonify(opportunities), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/opportunities/<int:id>', methods=['GET'])
def get_opportunity(id):
   
    try:
        opportunity = Opportunity.query.get_or_404(id)
        return opportunity_schema.jsonify(opportunity), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 404


@app.route('/opportunities/<int:id>', methods=['PUT'])
def update_opportunity(id):
   
    try:
        opportunity = Opportunity.query.get_or_404(id)
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Update fields if they exist in the request
        if 'title' in data:
            opportunity.title = data['title']
        if 'description' in data:
            opportunity.description = data['description']
        if 'type' in data:
            opportunity.type = data['type']
        if 'country' in data:
            opportunity.country = data['country']
        if 'deadline' in data:
            opportunity.deadline = datetime.strptime(data['deadline'], '%Y-%m-%d')
        if 'is_fully_funded' in data:
            opportunity.is_fully_funded = data['is_fully_funded']
        
        db.session.commit()
        return opportunity_schema.jsonify(opportunity), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400


@app.route('/opportunities/<int:id>', methods=['DELETE'])
def delete_opportunity(id):
   
    try:
        opportunity = Opportunity.query.get_or_404(id)
        db.session.delete(opportunity)
        db.session.commit()
        return jsonify({'message': 'Opportunity successfully deleted'}), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 400


@app.route('/opportunities/type/<string:type>', methods=['GET'])
def get_opportunities_by_type(type):
    
    try:
        opportunities = Opportunity.get_by_type(type)
        return opportunities_schema.jsonify(opportunities), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/opportunities/country/<string:country>', methods=['GET'])
def get_opportunities_by_country(country):
   
    try:
        opportunities = Opportunity.get_by_country(country)
        return opportunities_schema.jsonify(opportunities), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/opportunities/funded', methods=['GET'])
def get_fully_funded_opportunities():
    
    try:
        opportunities = Opportunity.get_fully_funded()
        return opportunities_schema.jsonify(opportunities), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/opportunities/search', methods=['GET'])
def search_opportunities():
   
    try:
        keyword = request.args.get('q', '')
        
        if not keyword:
            return jsonify({'error': 'Please provide a search keyword'}), 400
        
        # Case-insensitive search in title and description
        opportunities = Opportunity.query.filter(
            Opportunity.title.ilike(f'%{keyword}%') |
            Opportunity.description.ilike(f'%{keyword}%')
        ).all()
        
        return opportunities_schema.jsonify(opportunities), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 400