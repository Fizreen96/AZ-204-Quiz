import json
import requests

# Your questions data here
questions_data = [
    # Paste all your questions here in the format:
    {
        "id": 1,
        "text": "Question text here...",
        "options": [
            {"letter": "A", "text": "Option A text"},
            {"letter": "B", "text": "Option B text"},
            {"letter": "C", "text": "Option C text"},
            {"letter": "D", "text": "Option D text"}
        ],
        "answer": "C",
        "type": "multiple_choice",
        "explanation": "Explanation here..."
    },
    # Add more questions...
]

def upload_questions():
    response = requests.post(
        'http://localhost:5000/api/questions/upload',
        json={'questions': questions_data}
    )
    
    if response.status_code == 200:
        print("Upload successful!")
        print(response.json())
    else:
        print("Upload failed!")
        print(response.text)

if __name__ == '__main__':
    upload_questions()