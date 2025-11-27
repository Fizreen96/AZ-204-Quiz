import json
import re
import os

def extract_questions_from_text():
    """
    Extract questions from the PDF text you provided
    You'll need to copy-paste the PDF content here
    """
    
    # This is where you'll paste the PDF content
    pdf_text = """
PASTE THE ENTIRE PDF CONTENT HERE
    """
    
    questions = []
    current_question = {}
    lines = pdf_text.split('\n')
    i = 0
    
    while i < len(lines):
        line = lines[i].strip()
        
        # Look for question patterns
        if line.startswith('Question:') or line.startswith('Question :'):
            # Save previous question if exists
            if current_question:
                questions.append(current_question)
                current_question = {}
            
            # Extract question number
            q_num = re.findall(r'\d+', line)
            if q_num:
                current_question['id'] = int(q_num[0])
            else:
                current_question['id'] = len(questions) + 1
            
            current_question['text'] = ""
            current_question['options'] = []
            current_question['type'] = 'multiple_choice'
            
            # Get question text from next lines
            i += 1
            while i < len(lines) and not lines[i].strip().startswith(('A.', 'B.', 'C.', 'D.', 'Answer:')):
                if lines[i].strip() and not lines[i].strip().startswith('Question:'):
                    current_question['text'] += lines[i].strip() + " "
                i += 1
            
            current_question['text'] = current_question['text'].strip()
            
            # Get options
            while i < len(lines) and lines[i].strip().startswith(('A.', 'B.', 'C.', 'D.')):
                option_line = lines[i].strip()
                option_letter = option_line[0]
                option_text = option_line[2:].strip()
                current_question['options'].append({
                    'letter': option_letter,
                    'text': option_text
                })
                i += 1
            
            # Get answer
            while i < len(lines) and lines[i].strip().startswith('Answer:'):
                answer_line = lines[i].strip()
                answer = answer_line.replace('Answer:', '').strip()
                current_question['answer'] = answer
                i += 1
            
            # Get explanation if available
            if i < len(lines) and lines[i].strip().startswith('Explanation:'):
                explanation_line = lines[i].strip()
                current_question['explanation'] = explanation_line.replace('Explanation:', '').strip()
                i += 1
            else:
                current_question['explanation'] = 'No explanation available.'
        
        else:
            i += 1
    
    # Don't forget the last question
    if current_question:
        questions.append(current_question)
    
    return questions

def save_questions_to_file(questions, filename='questions.json'):
    """Save questions to a JSON file"""
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(questions, f, indent=2, ensure_ascii=False)
    print(f"Saved {len(questions)} questions to {filename}")

def load_questions_to_app():
    """Load questions into the running application"""
    questions = extract_questions_from_text()
    save_questions_to_file(questions, 'data/questions.json')
    return questions

if __name__ == '__main__':
    print("Extracting questions from PDF text...")
    questions = load_questions_to_app()
    print(f"Successfully extracted {len(questions)} questions!")