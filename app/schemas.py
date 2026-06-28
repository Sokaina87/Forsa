################################################################################
#  PROJECT        : Forsa Platform API                                         #
#                                                                              #
#  FILE           : schemas.py                                                 #
#                                                                              #
#  AUTHOR         : By Sokaina ER-RAMI                                         #
#                                                                              #
#  CREATED        : 2026-06-28                                                 #
#                                                                              #
################################################################################


from app import ma
from app.models import Opportunity
from marshmallow import fields, validate, ValidationError
from datetime import datetime


class OpportunitySchema(ma.SQLAlchemyAutoSchema):
    
    class Meta:
       
        # The model this schema is based on
        model = Opportunity
        
        # Create model instances when loading data
        load_instance = True
        
        # Include foreign keys in serialization
        include_fk = True
        
        # Explicitly list all fields to include in the output
        fields = (
            'id',              
            'title',           
            'description',     
            'type',            
            'country',         
            'deadline',        
            'is_fully_funded', 
            'created_at',      
            'updated_at'       
        )
    
    # Validates that the title is between 3 and 200 characters
    title = fields.Str(
        required=True,  # Must be provided
        validate=validate.Length(
            min=3, 
            max=200, 
            error='Title must be between 3 and 200 characters'
        )
    )
    
    # Description Field
    description = fields.Str(
        required=True,  # Must be provided
        validate=validate.Length(
            min=10, 
            max=1000, 
            error='Description must be between 10 and 1000 characters'
        )
    )
    
    # Type Field
    type = fields.Str(
        required=True,  # Must be provided
        validate=validate.OneOf(
            ['منحة', 'تدريب', 'مسابقة', 'وظيفة', 'أخرى'], 
            error='Invalid type. Choose from: منحة, تدريب, مسابقة, وظيفة, أخرى'
        )
    )
    
    # Country Field
    country = fields.Str(
        required=True,  # Must be provided
        validate=validate.Length(
            min=2, 
            max=100, 
            error='Country must be between 2 and 100 characters'
        )
    )
    
    # Deadline Field
    deadline = fields.DateTime(
        required=True,  # Must be provided
        format='%Y-%m-%d',  # Expected format: YYYY-MM-DD
        error='Invalid date format. Use YYYY-MM-DD'
    )
    
    # Is Fully Funded Field
    is_fully_funded = fields.Boolean(
        missing=False  # Default value if not provided
    )
    
    @staticmethod
    def validate_deadline(value):
       
        if value < datetime.now():
            raise ValidationError(
                'Deadline must be in the future'
            )


# Single object schema
opportunity_schema = OpportunitySchema()

# Multiple objects schema
opportunities_schema = OpportunitySchema(many=True)
