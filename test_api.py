import requests
import json

# Base URL
BASE_URL = "http://localhost:8000"

def test_register():
    """Test user registration"""
    url = f"{BASE_URL}/register"
    data = {"username": "testuser", "password": "testpass123"}
    response = requests.post(url, json=data)
    print(f"Register: {response.status_code} - {response.json()}")
    return response.status_code == 200

def test_login():
    """Test user login and return token"""
    url = f"{BASE_URL}/login"
    data = {"username": "testuser", "password": "testpass123"}
    response = requests.post(url, json=data)
    print(f"Login: {response.status_code} - {response.json()}")
    if response.status_code == 200:
        return response.json()["access_token"]
    return None

def test_create_note(token):
    """Test creating a note"""
    url = f"{BASE_URL}/notes"
    headers = {"Authorization": f"Bearer {token}"}
    data = {"title": "Test Note", "content": "This is a test note content"}
    response = requests.post(url, json=data, headers=headers)
    print(f"Create Note: {response.status_code} - {response.json()}")
    if response.status_code == 200:
        return response.json()["id"]
    return None

def test_get_notes(token):
    """Test getting all notes"""
    url = f"{BASE_URL}/notes"
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(url, headers=headers)
    print(f"Get Notes: {response.status_code} - {response.json()}")

def test_get_note(token, note_id):
    """Test getting a specific note"""
    url = f"{BASE_URL}/notes/{note_id}"
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(url, headers=headers)
    print(f"Get Note {note_id}: {response.status_code} - {response.json()}")

def test_update_note(token, note_id):
    """Test updating a note"""
    url = f"{BASE_URL}/notes/{note_id}"
    headers = {"Authorization": f"Bearer {token}"}
    data = {"title": "Updated Test Note", "content": "This content has been updated"}
    response = requests.put(url, json=data, headers=headers)
    print(f"Update Note {note_id}: {response.status_code} - {response.json()}")

def test_delete_note(token, note_id):
    """Test deleting a note"""
    url = f"{BASE_URL}/notes/{note_id}"
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.delete(url, headers=headers)
    print(f"Delete Note {note_id}: {response.status_code} - {response.json()}")

def main():
    """Run all tests"""
    print("Starting API tests...")
    print("Make sure the server is running on http://localhost:8000")
    print("-" * 50)
    
    # Test registration
    test_register()
    
    # Test login
    token = test_login()
    if not token:
        print("Failed to get token, stopping tests")
        return
    
    # Test creating a note
    note_id = test_create_note(token)
    if not note_id:
        print("Failed to create note, stopping tests")
        return
    
    # Test getting all notes
    test_get_notes(token)
    
    # Test getting specific note
    test_get_note(token, note_id)
    
    # Test updating note
    test_update_note(token, note_id)
    
    # Test deleting note
    test_delete_note(token, note_id)
    
    print("-" * 50)
    print("All tests completed!")

if __name__ == "__main__":
    main()
