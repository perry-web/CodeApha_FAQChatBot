from flask import Flask, render_template, request, jsonify
import nltk
import re
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# initialize Flask App and point to the existing `template` folder
app = Flask(__name__, template_folder='template')

# Download NLTK resources (harmless to call repeatedly)
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')


# Preprocessing Function
def preprocess_text(text: str):
    """Lowercase, tokenize, remove stopwords and non-alpha tokens, then lemmatize."""
    # use a lightweight regex tokenizer to avoid NLTK punkt dependency
    txt = (text or "").lower()
    tokens = re.findall(r"\b[a-zA-Z]+\b", txt)
    lemmatizer = WordNetLemmatizer()
    stop_words = set(stopwords.words('english'))
    processed = [lemmatizer.lemmatize(word) for word in tokens if word not in stop_words]
    return processed

'''
# Intent Recognition Function
def get_intent(processed_text):
    """Simple keyword-based intent recognition from token list."""
    if not processed_text:
        return "UnknownIntent"
    if "order" in processed_text:
        return "OrderIntent"
    if "help" in processed_text:
        return "HelpIntent"
    if "bye" in processed_text or "goodbye" in processed_text:
        return "ByeIntent"
    return "UnknownIntent"


# Response Generation Function
def chatbot_response(user_input: str) -> str:
    processed = preprocess_text(user_input)
    intent = get_intent(processed)
    if intent == "OrderIntent":
        return "Sure what would you like to order?"
    if intent == "HelpIntent":
        return "I am here to assist you. What do you need help with?"
    if intent == "ByeIntent":
        return "Goodbye! Have a great day."
    return "Sorry, I didn't understand that. Can you rephrase?"
'''

def get_intent(processed_text):
    """Keyword-ranking intent recognition. Returns the best intent or UnknownIntent.

    The function uses a mapping of intents to keyword sets and scores each intent
    by counting keyword matches in the processed token list. This simple ranking
    works well for FAQ-style, keyword-heavy queries and is easy to extend.
    """
    if not processed_text:
        return "UnknownIntent"

    # Define intent keywords (lowercase, lemmatized words expected)
    intent_keywords = {
        'OrderIntent': {'order', 'buy', 'purchase', 'shipping', 'checkout'},
        'HelpIntent': {'help', 'assist', 'support', 'question'},
        'ByeIntent': {'bye', 'goodbye', 'see', 'later'},
        'GreetingIntent': {'hi', 'hello', 'hey', 'goodmorning', 'goodafternoon', 'goodevening'},
        'PricingIntent': {'price', 'cost', 'pricing', 'howmuch', 'fee'},
        'ShippingIntent': {'ship', 'shipping', 'delivery', 'deliver', 'arrival'},
        'ReturnsIntent': {'return', 'refund', 'exchange', 'cancel'},
        'HoursIntent': {'hours', 'open', 'close', 'opening', 'closing', 'time'},
        'LocationIntent': {'location', 'where', 'address', 'store'},
        'AvailabilityIntent': {'available', 'stock', 'instock', 'availability'},
        'AccountIntent': {'account', 'login', 'sign', 'password', 'register'},
        'PaymentIntent': {'pay', 'payment', 'card', 'paypal', 'visa', 'mastercard'},
        'TechSupportIntent': {'error', 'bug', 'issue', 'problem', 'crash'},
        'PromoIntent': {'discount', 'promo', 'coupon', 'sale', 'deal'}
    }

    # Score intents by counting keyword matches
    scores = {}
    token_set = set(processed_text)
    for intent, keys in intent_keywords.items():
        scores[intent] = len(token_set & keys)

    # Pick best scoring intent
    best_intent = max(scores, key=lambda k: scores[k])
    best_score = scores[best_intent]

    # require at least one keyword match to avoid false positives
    if best_score <= 0:
        return 'UnknownIntent'
    return best_intent


def chatbot_response(user_input: str) -> str:
    processed = preprocess_text(user_input)
    intent = get_intent(processed)

    # FAQ mapping for common intents (extend these answers to match your product)
    faq_answers = {
        'PricingIntent': "Our prices vary by product you can see product prices on each product page. We also run seasonal discounts; sign up for our newsletter for the best deals.",
        'ShippingIntent': "Standard shipping takes 3-7 business days. Expedited options (1-2 days) are available at checkout. Shipping costs depend on weight and destination.",
        'ReturnsIntent': "You can return most items within 30 days in original condition for a full refund. Some items like perishable goods are final sale.",
        'HoursIntent': "Our support hours are Monday–Friday 9:00–18:00 (local time). Orders can be placed 24/7 online.",
        'LocationIntent': "We operate online; if we have physical stores their addresses are listed on our 'Stores' page.",
        'AvailabilityIntent': "To check availability, open the product page it shows stock status. If an item is out of stock you can join the waitlist.",
        'AccountIntent': "For account issues, try resetting your password using the 'Forgot password' link on the login page. If that doesn't help, contact support with your account email.",
        'PaymentIntent': "We accept major cards (Visa, Mastercard) and PayPal. If a payment fails, please check your card details and try again or contact your bank.",
        'TechSupportIntent': "If you're seeing an error, please provide the error message and steps to reproduce. Our technical team will take a look.",
        'PromoIntent': "Promo codes can be applied at checkout. They occasionally have expiration dates or product restrictions check the terms for each code.",
        'OrderIntent': "Sure I can help with orders. Do you want to place a new order, check an existing order, or change/cancel an order?",
        'HelpIntent': "I'm here to help tell me what you need and I'll do my best to assist or connect you with a human agent.",
        'GreetingIntent': "Hi! How can I help you today?",
        'ByeIntent': "Goodbye! If you need anything else, just come back and chat with me."
    }

    # If we have a direct FAQ answer for the intent, return it
    if intent in faq_answers:
        return faq_answers[intent]

    # If unknown intent, attempt a token-overlap based FAQ lookup as a last resort
    if intent == 'UnknownIntent':
        # simple keyword-based FAQ bank for direct substring matching
        faq_bank = {
            'how much': faq_answers.get('PricingIntent'),
            'price': faq_answers.get('PricingIntent'),
            'shipping': faq_answers.get('ShippingIntent'),
            'return': faq_answers.get('ReturnsIntent'),
            'refund': faq_answers.get('ReturnsIntent'),
            'hours': faq_answers.get('HoursIntent'),
            'where': faq_answers.get('LocationIntent'),
            'available': faq_answers.get('AvailabilityIntent'),
            'account': faq_answers.get('AccountIntent'),
            'payment': faq_answers.get('PaymentIntent'),
            'error': faq_answers.get('TechSupportIntent')
        }

        low_text = (user_input or '').lower()
        for k, ans in faq_bank.items():
            if k in low_text and ans:
                return ans

    # final fallback
    return "Sorry, I didn't understand that. Can you rephrase or ask about our pricing, shipping, returns, or account?"

# Routes
@app.route('/')
def home():
    return render_template('index.html')


@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get("message", "")
    response = chatbot_response(user_input)
    return jsonify({"response": response})


# Run Flask App
if __name__ == '__main__':
    app.run(debug=True)
