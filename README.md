````markdown
# CodeAlpha FAQ Chatbot 🤖

## Project Overview

This project is an AI-based FAQ Chatbot developed as part of the CodeAlpha Artificial Intelligence Internship.

The chatbot allows users to ask questions related to college facilities and services. It uses Natural Language Processing (NLP) techniques to find the most similar question from a predefined FAQ dataset and return the corresponding answer.

## Features

- Simple and user-friendly chatbot interface
- FAQ-based question answering
- Text preprocessing
- TF-IDF vectorization
- Cosine similarity matching
- Flask backend
- Interactive web interface
- Handles differently worded questions

## Technologies Used

- Python
- Flask
- NLTK
- Scikit-learn
- HTML
- CSS
- JavaScript
- JSON

## How It Works

The chatbot follows this workflow:

User enters a question

↓

Text preprocessing

↓

TF-IDF vectorization

↓

Cosine similarity calculation

↓

Find the most similar FAQ

↓

Return the corresponding answer

↓

Display the answer in the chatbot interface

## Project Structure

```text
CodeAlpha_FAQChatbot
│
├── app.py
├── chatbot.py
├── faq_data.json
├── requirements.txt
├── README.md
│
└── templates
    └── index.html
````

## Installation

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
```

### 2. Open the project folder

```bash
cd CodeAlpha_FAQChatbot
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

## Running the Project

Run the Flask application:

```bash
python app.py
```

The application will run at:

```text
http://127.0.0.1:5000
```

Open this address in your web browser.

## Example

### User Question

```text
What time does college begin?
```

### Chatbot Response

```text
The college starts at 8:30 AM.
```

## Task Requirements Covered

This project covers the main requirements of the CodeAlpha FAQ Chatbot task:

* FAQ collection
* NLP-based text preprocessing
* Similarity matching using cosine similarity
* Display of the best matching answer
* Simple chatbot web interface

## Future Improvements

* Add a larger FAQ dataset
* Add voice input
* Add text-to-speech
* Add conversation history
* Improve NLP preprocessing
* Add database support
* Deploy the chatbot online

## Author

Developed as part of the CodeAlpha Artificial Intelligence Internship.

```
```
