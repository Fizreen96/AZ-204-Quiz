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
        self.load_questions()
    
    def load_questions(self):
        """Load questions from JSON file or use sample if file doesn't exist"""
        try:
            if os.path.exists('data/questions.json'):
                with open('data/questions.json', 'r', encoding='utf-8') as f:
                    self.questions = json.load(f)
                print(f"Loaded {len(self.questions)} questions from JSON file")
            else:
                self.load_sample_questions()
                print(f"Loaded {len(self.questions)} sample questions (JSON file not found)")
        except Exception as e:
            print(f"Error loading questions: {e}")
            self.load_sample_questions()
            print(f"Loaded {len(self.questions)} sample questions (fallback)")
    
    def load_sample_questions(self):
        """Fallback sample questions"""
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
            },
            {
                'id': 2,
                'text': 'You are developing an application that uses Azure Blob storage. The application must read the transaction logs of all the changes that occur to the blobs and the blob metadata in the storage account for auditing purposes. What should you do?',
                'options': [
                    {'letter': 'A', 'text': 'Process all Azure Blob storage events by using Azure Event Grid.'},
                    {'letter': 'B', 'text': 'Enable the change feed on the storage account and process all changes.'},
                    {'letter': 'C', 'text': 'Process all Azure Storage Analytics logs for successful blob events.'},
                    {'letter': 'D', 'text': 'Use the Azure Monitor HTTP Data Collector API.'}
                ],
                'answer': 'B',
                'type': 'multiple_choice',
                'explanation': 'The change feed provides ordered, guaranteed, durable, immutable, read-only log of all changes that occur to the blobs and blob metadata in your storage account.'
            }
        ]
        
        # Add more sample questions
        for i in range(3, 51):
            sample_questions.append({
                'id': i,
                'text': f'Sample question {i}: Which Azure service should you use for serverless computing?',
                'options': [
                    {'letter': 'A', 'text': 'Azure Virtual Machines'},
                    {'letter': 'B', 'text': 'Azure App Service'},
                    {'letter': 'C', 'text': 'Azure Functions'},
                    {'letter': 'D', 'text': 'Azure Kubernetes Service'}
                ],
                'answer': 'C',
                'type': 'multiple_choice',
                'explanation': f'Azure Functions is a serverless compute service that enables you to run code on-demand without having to explicitly provision or manage infrastructure.'
            })
        
        self.questions = sample_questions
    
    def get_random_questions(self, count=50):
        if count > len(self.questions):
            count = len(self.questions)
        return random.sample(self.questions, count)
    
    def get_question_by_id(self, question_id):
        for q in self.questions:
            if q['id'] == question_id:
                return q
        return None

# Initialize question bank
question_bank = QuestionBank()

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'total_questions': len(question_bank.questions)})

@app.route('/api/questions/random', methods=['GET'])
def get_random_questions():
    count = int(request.args.get('count', 50))
    questions = question_bank.get_random_questions(count)
    return jsonify({
        'questions': questions, 
        'total': len(questions),
        'message': f'Retrieved {len(questions)} random questions'
    })

@app.route('/api/questions/<int:question_id>', methods=['GET'])
def get_question(question_id):
    question = question_bank.get_question_by_id(question_id)
    if question:
        return jsonify(question)
    return jsonify({'error': 'Question not found'}), 404

@app.route('/api/questions/validate', methods=['POST'])
def validate_answers():
    user_answers = request.json.get('answers', {})
    results = {}
    score = 0
    
    for q_id, user_answer in user_answers.items():
        question = question_bank.get_question_by_id(int(q_id))
        if question:
            correct = str(user_answer).strip().lower() == str(question['answer']).strip().lower()
            results[q_id] = {
                'correct': correct,
                'user_answer': user_answer,
                'correct_answer': question['answer'],
                'explanation': question.get('explanation', 'No explanation available.')
            }
            if correct:
                score += 1
    
    total_questions = len(user_answers)
    percentage = (score / total_questions * 100) if total_questions > 0 else 0
    
    return jsonify({
        'score': score,
        'total': total_questions,
        'percentage': round(percentage, 2),
        'results': results,
        'passed': percentage >= 70
    })

@app.route('/api/questions/count', methods=['GET'])
def get_question_count():
    return jsonify({'total_questions': len(question_bank.questions)})

@app.route('/api/questions/upload', methods=['POST'])
def upload_questions():
    """Upload new questions"""
    try:
        # Debug: Print what we received
        print("Received upload request")
        
        new_questions = request.json.get('questions', [])
        print(f"Attempting to upload {len(new_questions)} questions")
        
        # Validate the questions
        if not isinstance(new_questions, list):
            return jsonify({'error': 'Questions must be provided as a list'}), 400
        
        # Assign IDs if not provided
        next_id = len(question_bank.questions) + 1
        for question in new_questions:
            if 'id' not in question:
                question['id'] = next_id
                next_id += 1
            
            # Ensure required fields exist
            if 'text' not in question:
                return jsonify({'error': 'Each question must have a "text" field'}), 400
            if 'answer' not in question:
                return jsonify({'error': 'Each question must have an "answer" field'}), 400
            
            # Ensure options is a list
            if 'options' not in question:
                question['options'] = []
            if 'type' not in question:
                question['type'] = 'multiple_choice'
            if 'explanation' not in question:
                question['explanation'] = 'No explanation available.'
        
        # Add to existing questions
        question_bank.questions.extend(new_questions)
        
        # Save to file
        os.makedirs('data', exist_ok=True)
        with open('data/questions.json', 'w', encoding='utf-8') as f:
            json.dump(question_bank.questions, f, indent=2, ensure_ascii=False)
        
        print(f"Successfully saved {len(new_questions)} questions. Total: {len(question_bank.questions)}")
        
        return jsonify({
            'message': f'Successfully uploaded {len(new_questions)} questions',
            'total_questions': len(question_bank.questions)
        })
    
    except Exception as e:
        print(f"Upload error: {e}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    os.makedirs('data', exist_ok=True)
    print(f"Starting AZ-204 Quiz API with {len(question_bank.questions)} questions")
    print("API endpoints:")
    print("  GET  /api/health")
    print("  GET  /api/questions/random?count=50")
    print("  GET  /api/questions/<id>")
    print("  POST /api/questions/validate")
    print("  GET  /api/questions/count")
    print("  POST /api/questions/upload")
    print("API running on: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)