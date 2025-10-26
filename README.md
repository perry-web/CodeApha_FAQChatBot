# FAQ Chatbot

A simple yet intelligent Flask-based chatbot that handles common customer service questions using natural language processing and a keyword-ranking intent system.

## Features

- Smart intent detection with keyword ranking
- Handles 14+ common customer intents:
  - Orders and purchases
  - Pricing inquiries
  - Shipping information
  - Returns and refunds
  - Business hours
  - Store locations
  - Product availability
  - Account management
  - Payment methods
  - Technical support
  - Promotions and discounts
- Fallback FAQ matching for unknown queries
- Clean, modern chat interface
- Real-time responses via Flask API
- NLTK-powered text processing

## Setup

1. Install Python dependencies:
```bash
pip install flask nltk
```

2. Download required NLTK data (first time only):
```python
import nltk
nltk.download('stopwords')
nltk.download('wordnet')
```

3. Run the Flask app:
```bash
python index.py
```

4. Open http://127.0.0.1:5000 in your browser

## Project Structure

```
├── index.py           # Flask app + chatbot logic
├── static/
│   └── style.css     # Chat UI styling
└── template/
    └── index.html    # Chat interface
```

## How It Works

1. **Text Processing**: User input is tokenized, lemmatized, and cleaned using NLTK and regex
2. **Intent Detection**: A keyword-ranking system scores intents based on token matches
3. **Response Generation**: Intents map to detailed FAQ responses
4. **Fallback Handling**: Unknown queries trigger substring-based FAQ matching

## API Endpoints

- `GET /` - Serves the chat interface
- `POST /chat` - Accepts messages and returns bot responses
  ```json
  // Request
  { "message": "What are your shipping options?" }
  
  // Response
  { "response": "Standard shipping takes 3-7 business days..." }
  ```

## Example Queries

The bot understands questions like:
- "How much does shipping cost?"
- "What's your return policy?"
- "Where are your stores located?"
- "How do I reset my password?"
- "Do you have any promo codes?"
- "What payment methods do you accept?"

## Customization

To extend the chatbot:
1. Add new intents and keywords in `get_intent()`
2. Add corresponding responses in `faq_answers`
3. Optionally add fallback matches in `faq_bank`

## Future Improvements

Potential enhancements:
- TF-IDF + cosine similarity for better FAQ matching
- Expanded keyword sets and synonyms
- Confidence scoring for responses
- Message history persistence
- Chat UI enhancements (typing indicators, timestamps)

## Contributing

Feel free to:
- Add more intents and FAQ responses
- Improve the text processing
- Enhance the chat interface
- Add automated tests

## License

MIT License - feel free to use and modify for your needs.
