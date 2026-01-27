"""Tests for the Round 2 data pipeline (Disciplined Approach).

In Round 2, you'll write tests for each function BEFORE integrating them.

This is part of the VERIFY step in the Plan → Build → Verify → Integrate workflow.

Suggested test structure:

def test_fetch_data():
    '''Test that fetch_data returns a list of users'''
    from src.pipeline_round2 import fetch_data
    users = fetch_data()
    assert isinstance(users, list)
    assert len(users) > 0
    assert 'name' in users[0]

def test_transform_data():
    '''Test that transform_data converts to correct format'''
    from src.pipeline_round2 import transform_data
    sample_users = [
        {'id': 1, 'name': 'Test', 'email': 'test@example.com',
         'company': {'name': 'TestCo'}, 'address': {'city': 'TestCity', 'zipcode': '12345'}}
    ]
    result = transform_data(sample_users)
    assert isinstance(result, list)
    assert len(result) == 1
    # Add more assertions based on your transform logic

def test_save_to_db():
    '''Test that save_to_db works with sample data'''
    # Test with a small sample
    pass

# Run with: pytest tests/test_pipeline_round2.py -v
"""

# Your Round 2 tests will go here!