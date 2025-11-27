import json
import re

def extract_questions_from_text(pdf_text):
    """
    Extract questions from PDF text and convert to JSON format
    """
    questions = []
    lines = pdf_text.split('\n')
    i = 0
    
    while i < len(lines):
        line = lines[i].strip()
        
        # Look for question patterns
        if re.match(r'^Question:\s*\d+', line) or re.match(r'^Question\s*\d+', line):
            question = {
                'id': 0,
                'text': '',
                'options': [],
                'answer': '',
                'type': 'multiple_choice',
                'explanation': ''
            }
            
            # Extract question number
            q_num_match = re.search(r'\d+', line)
            if q_num_match:
                question['id'] = int(q_num_match.group())
            
            # Collect question text
            i += 1
            question_text = []
            while i < len(lines) and not re.match(r'^[A-D]\.', lines[i].strip()) and not lines[i].strip().startswith('Answer:'):
                if lines[i].strip() and not re.match(r'^Question:\s*\d+', lines[i].strip()):
                    question_text.append(lines[i].strip())
                i += 1
            
            question['text'] = ' '.join(question_text).strip()
            
            # Collect options
            while i < len(lines) and re.match(r'^[A-D]\.', lines[i].strip()):
                option_line = lines[i].strip()
                option_letter = option_line[0]
                option_text = option_line[2:].strip()
                question['options'].append({
                    'letter': option_letter,
                    'text': option_text
                })
                i += 1
            
            # Get answer
            while i < len(lines) and lines[i].strip().startswith('Answer:'):
                answer_line = lines[i].strip()
                question['answer'] = answer_line.replace('Answer:', '').strip()
                i += 1
            
            # Get explanation if available
            explanation_lines = []
            while i < len(lines) and lines[i].strip().startswith('Explanation:'):
                explanation_lines.append(lines[i].strip().replace('Explanation:', '').strip())
                i += 1
            if explanation_lines:
                question['explanation'] = ' '.join(explanation_lines)
            else:
                question['explanation'] = 'No explanation available.'
            
            questions.append(question)
        
        # Handle DRAG DROP questions
        elif 'DRAG DROP' in line:
            question = {
                'id': len(questions) + 1,
                'text': '',
                'options': [],
                'answer': '',
                'type': 'drag_drop',
                'explanation': ''
            }
            
            # Collect drag drop question text
            i += 1
            question_text = [line]  # Include the DRAG DROP line
            while i < len(lines) and not lines[i].strip().startswith('Answer:'):
                if lines[i].strip() and not re.match(r'^Question:\s*\d+', lines[i].strip()):
                    question_text.append(lines[i].strip())
                i += 1
            
            question['text'] = ' '.join(question_text).strip()
            
            # Get answer for drag drop
            while i < len(lines) and lines[i].strip().startswith('Answer:'):
                answer_line = lines[i].strip()
                question['answer'] = answer_line.replace('Answer:', '').strip()
                i += 1
            
            # Get explanation
            explanation_lines = []
            while i < len(lines) and (lines[i].strip().startswith('Explanation:') or lines[i].strip().startswith('Reference:')):
                explanation_lines.append(lines[i].strip())
                i += 1
            if explanation_lines:
                question['explanation'] = ' '.join(explanation_lines)
            else:
                question['explanation'] = 'No explanation available.'
            
            questions.append(question)
        
        else:
            i += 1
    
    return questions

def save_questions_to_file(questions, filename='data/questions.json'):
    """Save questions to JSON file"""
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(questions, f, indent=2, ensure_ascii=False)
    print(f"✅ Saved {len(questions)} questions to {filename}")

# Example usage
if __name__ == '__main__':
    # Paste your PDF content between the triple quotes
    pdf_content = """
PASTE THE ENTIRE PDF CONTENT HERE
    """
    
    print("Extracting questions from PDF text...")
    questions = extract_questions_from_text(pdf_content)
    save_questions_to_file(questions)
    print(f"🎉 Successfully converted {len(questions)} questions to JSON format!")