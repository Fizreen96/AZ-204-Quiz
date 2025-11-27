import json

def convert_manual_questions():
    """
    Use this function to manually convert questions from the PDF
    Copy-paste questions here and run this script
    """
    questions = []
    
    # Template for multiple choice questions:
    questions.append({
        "id": 1,
        "text": "PASTE QUESTION TEXT HERE",
        "options": [
            {"letter": "A", "text": "OPTION A TEXT"},
            {"letter": "B", "text": "OPTION B TEXT"}, 
            {"letter": "C", "text": "OPTION C TEXT"},
            {"letter": "D", "text": "OPTION D TEXT"}
        ],
        "answer": "CORRECT LETTER",
        "type": "multiple_choice",
        "explanation": "PASTE EXPLANATION HERE"
    })
    
    # Template for drag-drop questions:
    questions.append({
        "id": 2,
        "text": "DRAG DROP - PASTE QUESTION TEXT HERE",
        "options": [],
        "answer": "CORRECT ANSWER TEXT",
        "type": "drag_drop", 
        "explanation": "PASTE EXPLANATION HERE"
    })
    
    # Save to file
    with open('data/questions.json', 'w', encoding='utf-8') as f:
        json.dump(questions, f, indent=2, ensure_ascii=False)
    
    print(f"Saved {len(questions)} questions to data/questions.json")

if __name__ == '__main__':
    convert_manual_questions()