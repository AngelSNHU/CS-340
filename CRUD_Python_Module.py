# Example Python Code to Insert a Document 

from pymongo import MongoClient 
from pymongo.errors import PyMongoError

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, username, password): 
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # Use login information that's passed into the class.
        # 
        # Connection Variables 
        # 
        USER = username 
        PASS = password 
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        # 
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER,PASS,HOST,PORT)) 
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)] 
            
    # Create animal record.
    def create(self, data):
        """Add animal record and report if it's saved."""
        # Make sure animal data is dictionary with content.
        if not isinstance(data, dict) or not data:
            return False

        try:
            result = self.collection.insert_one(data)
            return result.acknowledged
        except PyMongoError:
            return False

    # Read animal records.
    
    
    def read(self, query):
        """Find animal records that match the search and return a list."""
        # Check that the search information is a dictionary.
        if not isinstance(query, dict):
            return []

        try:
            # Convert the results from find() into  list.
            return list(self.collection.find(query))
        except PyMongoError:
            return []
        
    def update(self, query, changes):
        """Update matching animal records and return the number changed."""
        # Require a filter and at least one field to change.
        if not isinstance(query, dict) or not query:
            return 0
        if not isinstance(changes, dict) or not changes:
            return 0

        try:
            result = self.collection.update_many(query, {"$set": changes})
            return result.modified_count
        except PyMongoError:
            return 0
        
    def delete(self, query):
        """Remove matching animal records and return the number removed."""
        # Require a filter to prevent deleting the entire collection.
        if not isinstance(query, dict) or not query:
            return 0

        try:
            result = self.collection.delete_many(query)
            return result.deleted_count
        except PyMongoError:
            return 0