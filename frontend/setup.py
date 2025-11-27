import os
import subprocess

def create_directory_structure():
    directories = [
        'backend/data',
        'frontend/src',
        'frontend/public'
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"Created: {directory}")

def create_backend_files():
    # requirements.txt
    with open('backend/requirements.txt', 'w') as f:
        f.write('flask==2.3.3\nflask-cors==4.0.0\n')
    
    # app.py (use the full Python code from above)
    app_py_content = """
from flask import Flask, jsonify, request
from flask_cors import CORS
import random
import json
import os

app = Flask(__name__)
CORS(app)

class QuestionBank:
    def __init__(self):
        self.questions = []
        self.load_sample_questions()
    
    def load_sample_questions(self):
        sample_questions = [
            {
                'id': 1,
                'text': 'You have two Hyper-V hosts named Host1 and Host2. Host1 has an Azure virtual machine named VM1 that was deployed by using a custom Azure Resource Manager template. You need to move VM1 to Host2. What should you do?',
                'options': [
                    {'letter': 'A', 'text': 'From the Update management blade, click Enable.'},
                    {'letter': 'B', 'text': 'From the Overview blade, move VM1 to a different subscription.'},
                    {'letter': 'C', 'text': 'From the Redeploy blade, click Redeploy.'},
                    {'letter': 'D', 'text': 'From the Profile blade, modify the usage location.'}
                ],
                'answer': 'C',
                'type': 'multiple_choice',
                'explanation': 'When you redeploy a VM, it moves the VM to a new node within the Azure infrastructure and then powers it back on, retaining all your configuration options and associated resources.'
            }
        ]
        
        for i in range(2, 51):
            sample_questions.append({
                'id': i,
                'text': f'Sample question {i} about Azure development.',
                'options': [
                    {'letter': 'A', 'text': 'Option A'},
                    {'letter': 'B', 'text': 'Option B'},
                    {'letter': 'C', 'text': 'Option C'},
                    {'letter': 'D', 'text': 'Option D'}
                ],
                'answer': 'A',
                'type': 'multiple_choice',
                'explanation': f'Explanation for question {i}'
            })
        
        self.questions = sample_questions
        print(f"Loaded {len(self.questions)} questions")
    
    def get_random_questions(self, count=50):
        if count > len(self.questions):
            count = len(self.questions)
        return random.sample(self.questions, count)

question_bank = QuestionBank()

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'total_questions': len(question_bank.questions)})

@app.route('/api/questions/random', methods=['GET'])
def get_random_questions():
    count = int(request.args.get('count', 50))
    questions = question_bank.get_random_questions(count)
    return jsonify({'questions': questions, 'total': len(questions)})

@app.route('/api/questions/validate', methods=['POST'])
def validate_answers():
    user_answers = request.json.get('answers', {})
    score = sum(1 for q_id, answer in user_answers.items() 
                if question_bank.get_question_by_id(int(q_id)) and 
                str(answer).lower() == str(question_bank.get_question_by_id(int(q_id))['answer']).lower())
    
    return jsonify({
        'score': score,
        'total': len(user_answers),
        'percentage': round((score / len(user_answers)) * 100, 2) if user_answers else 0
    })

if __name__ == '__main__':
    print(f"Starting with {len(question_bank.questions)} questions")
    app.run(debug=True, host='0.0.0.0', port=5000)
"""
    
    with open('backend/app.py', 'w') as f:
        f.write(app_py_content)

def main():
    print("Setting up AZ-204 Quiz Application...")
    create_directory_structure()
    create_backend_files()
    print("Setup complete!")
    print("\nNext steps:")
    print("1. cd backend && py -m pip install -r requirements.txt")
    print("2. py app.py")
    print("3. In another terminal: cd frontend && npm install && npm start")

if __name__ == '__main__':
    main()