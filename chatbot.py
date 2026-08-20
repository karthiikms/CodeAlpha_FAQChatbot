import json 
import nltk 
import string

from sklearn.feature_extraction.text import TfidfVectorizer 
from sklearn.metrics.pairwise import cosine_similarity

# Load FAQ data 
with open("faq_data.json", "r", encoding="utf-8") as file: 
    faqs = json.load(file)

# Preprocess text 
def preprocess(text): 
    text = text.lower() 
    text = text.translate(str.maketrans("", "", string.punctuation)) 
    return text

# Extract questions from FAQ dataset 
questions = [preprocess(faq["question"]) for faq in faqs] 

# Convert questions into TF-IDF vectors 
vectorizer = TfidfVectorizer() 
question_vectors = vectorizer.fit_transform(questions)

# Find the best answer 
def get_response(user_question):

    user_question = preprocess(user_question)

    # Convert user's question into TF-IDF vector 
    user_vector = vectorizer.transform([user_question])

    # Calculate cosine similarity 
    similarities = cosine_similarity(user_vector, question_vectors)

    # Find the most similar FAQ 
    best_match_index = similarities.argmax() 
    best_score = similarities[0][best_match_index]

    # Minimum similarity threshold 
    if best_score < 0.2: 
        return "Sorry, I couldn't find a suitable answer to your question." 

    return faqs[best_match_index]["answer"]

    # Test chatbot 
    if __name__ == "__main__":

        print("FAQ Chatbot is running!") 
        print("Type 'exit' to stop.")

        while True: 

            user_input = input("You: ") 
            
            if user_input.lower() == "exit": 
                print("Chatbot: Goodbye!") 
                break 
                
            response = get_response(user_input) 
            
            print("Chatbot:", response)