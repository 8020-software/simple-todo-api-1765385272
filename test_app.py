import unittest
import json
from app import app

class TodoAPITestCase(unittest.TestCase):
    
    def setUp(self):
        self.app = app.test_client()
        app.config['TESTING'] = True
        
        # Clear todos before each test
        with app.app_context():
            from app import todos
            todos.clear()
    
    def test_get_todos_empty(self):
        response = self.app.get('/todos')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(json.loads(response.data), [])
    
    def test_create_todo(self):
        todo_data = {'title': 'Test todo'}
        response = self.app.post('/todos', 
                                 data=json.dumps(todo_data),
                                 content_type='application/json')
        self.assertEqual(response.status_code, 201)
        
        data = json.loads(response.data)
        self.assertEqual(data['title'], 'Test todo')
        self.assertFalse(data['completed'])
        self.assertIn('id', data)
        self.assertIn('created_at', data)
    
    def test_create_todo_missing_title(self):
        response = self.app.post('/todos', 
                                 data=json.dumps({}),
                                 content_type='application/json')
        self.assertEqual(response.status_code, 400)
        self.assertIn('Title is required', response.get_data(as_text=True))
    
    def test_create_todo_empty_title(self):
        todo_data = {'title': ''}
        response = self.app.post('/todos', 
                                 data=json.dumps(todo_data),
                                 content_type='application/json')
        self.assertEqual(response.status_code, 400)
        self.assertIn('Title cannot be empty', response.get_data(as_text=True))
    
    def test_get_todos_with_data(self):
        # Create a todo first
        todo_data = {'title': 'Test todo'}
        self.app.post('/todos', 
                     data=json.dumps(todo_data),
                     content_type='application/json')
        
        response = self.app.get('/todos')
        self.assertEqual(response.status_code, 200)
        
        data = json.loads(response.data)
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['title'], 'Test todo')
    
    def test_delete_todo(self):
        # Create a todo first
        todo_data = {'title': 'Test todo'}
        create_response = self.app.post('/todos', 
                                       data=json.dumps(todo_data),
                                       content_type='application/json')
        todo_id = json.loads(create_response.data)['id']
        
        # Delete the todo
        response = self.app.delete(f'/todos/{todo_id}')
        self.assertEqual(response.status_code, 200)
        
        deleted_data = json.loads(response.data)
        self.assertEqual(deleted_data['id'], todo_id)
        
        # Verify it's deleted
        get_response = self.app.get('/todos')
        self.assertEqual(len(json.loads(get_response.data)), 0)
    
    def test_delete_todo_not_found(self):
        response = self.app.delete('/todos/non-existent-id')
        self.assertEqual(response.status_code, 404)
        self.assertIn('Todo not found', response.get_data(as_text=True))
    
    def test_update_todo(self):
        # Create a todo first
        todo_data = {'title': 'Test todo'}
        create_response = self.app.post('/todos', 
                                       data=json.dumps(todo_data),
                                       content_type='application/json')
        todo_id = json.loads(create_response.data)['id']
        
        # Update the todo
        update_data = {'title': 'Updated todo', 'completed': True}
        response = self.app.put(f'/todos/{todo_id}', 
                               data=json.dumps(update_data),
                               content_type='application/json')
        self.assertEqual(response.status_code, 200)
        
        updated_data = json.loads(response.data)
        self.assertEqual(updated_data['title'], 'Updated todo')
        self.assertTrue(updated_data['completed'])
        self.assertIn('updated_at', updated_data)
    
    def test_update_todo_not_found(self):
        update_data = {'title': 'Updated todo'}
        response = self.app.put('/todos/non-existent-id', 
                               data=json.dumps(update_data),
                               content_type='application/json')
        self.assertEqual(response.status_code, 404)
        self.assertIn('Todo not found', response.get_data(as_text=True))
    
    def test_update_todo_empty_title(self):
        # Create a todo first
        todo_data = {'title': 'Test todo'}
        create_response = self.app.post('/todos', 
                                       data=json.dumps(todo_data),
                                       content_type='application/json')
        todo_id = json.loads(create_response.data)['id']
        
        # Try to update with empty title
        update_data = {'title': ''}
        response = self.app.put(f'/todos/{todo_id}', 
                               data=json.dumps(update_data),
                               content_type='application/json')
        self.assertEqual(response.status_code, 400)
        self.assertIn('Title cannot be empty', response.get_data(as_text=True))

if __name__ == '__main__':
    unittest.main()