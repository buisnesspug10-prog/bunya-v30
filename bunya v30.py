import streamlit as st
import yfinance as yf
import requests
import random

# --- Stock logic ---
fallback_symbols = {
    "nvidia": "NVDA",
    "apple": "AAPL",
    "tesla": "TSLA",
    "microsoft": "MSFT",
    "amazon": "AMZN",
    "google": "GOOGL",
    "meta": "META",
    "facebook": "META",
    "roblox": "RBLX",
    "bhp": "BHP.AX",
    "rio tinto": "RIO.AX",
    "vodafone": "VOD.L",
    "barclays": "BARC.L",
    "plug power": "PLUG",
    "tpg telecom": "TPG.AX",
    "fortescue metals": "FMG.AX"
}

def get_stock_price(symbol):
    try:
        ticker = yf.Ticker(symbol)
        data = ticker.history(period="1d")
        if not data.empty:
            return data['Close'].iloc[0]
        return None
    except:
        return None

def find_symbol_by_name(name):
    name = name.lower()
    for word in ["my", "stock", "shares", "company"]:
        name = name.replace(word, "")
    name = name.strip()
    if not name:
        return None, None
    if name in fallback_symbols:
        return fallback_symbols[name], name.title()
    try:
        search_url = f"https://query1.finance.yahoo.com/v1/finance/search?q={name}"
        response = requests.get(search_url)
        result = response.json()
        if "quotes" in result and len(result["quotes"]) > 0:
            for quote in result["quotes"]:
                if quote.get("quoteType") == "EQUITY":
                    return quote["symbol"].upper(), quote.get("shortname", quote["symbol"])
    except:
        pass
    return None, None

# --- Aboriginal-inspired stock advice ---
def generate_advice(company_name, price):
    techniques = [
        ("low entry point", "Observe patiently, track trends like tracking animals, and strike at the right moment."),
        ("moderate growth", "Monitor growth cycles, adapt to changes like seasonal farming, and prepare for the next opportunity."),
        ("high value", "Take profits while conserving assets, avoid overexploitation, and plan for future stability like storing food for lean seasons.")
    ]

    if price < 100:
        action = "Buy"
        technique = techniques[0]
    elif price <= 200:
        action = "Wait"
        technique = techniques[1]
    else:
        action = "Sell"
        technique = techniques[2]

    friendly_comments = [
        "I hope this helps you make a wise choice.",
        "Remember, patience and observation are key.",
        "Trust your instincts and watch the trends carefully.",
        "Always plan for the long term.",
        "Think sustainably and keep learning."
    ]

    comment = random.choice(friendly_comments)
    return f"{company_name} (${price:.2f}) — {action}. Inspired by Aboriginal strategy '{technique[0]}': {technique[1]} {comment}"

# --- Expanded fallback responses ---
general_fallbacks = [
    "Could you tell me a bit more so I can help you?",
    "I’m not sure about that, but I can help with stock advice if you like.",
    "Let's focus on your investments. What company are you interested in?",
    "I can provide advice based on Aboriginal-inspired strategies. Which stock do you want to check?",
    "I may not know that, but I can guide you on market trends and investment ideas.",
    "Tell me about a stock you’re thinking of, and I can provide some insights."
]

greeting_responses = [
    "Hello! How can I help you with your investments today?",
    "Hi! Ready to explore the market wisely?",
    "Hey! Let’s see how we can plan your investments.",
    "Greetings! Which stock would you like to learn about?"
]

# --- Bunya response function with Easter egg ---
def get_bunya_response(user_input):
    user_input_lower = user_input.lower().strip()
    action_keywords = ["should i invest in", "should i buy", "should i sell"]

    # --- Easter egg ---
    if user_input_lower == "i want to peg you":
        return "Liana, I know it's you."

    # Check for stock-related question
    for keyword in action_keywords:
        if keyword in user_input_lower:
            company_input = user_input_lower.split(keyword)[-1].strip()
            symbol, company_name = find_symbol_by_name(company_input)
            if not symbol:
                return f"I couldn’t find data for '{company_input}', but keep exploring."
            price = get_stock_price(symbol)
            if not price:
                return f"{company_name} seems to have unavailable pricing at the moment. Try again later."
            return generate_advice(company_name, price)

    # Greetings
    greetings = ["hello", "hi", "hey", "greetings"]
    if any(greet in user_input_lower for greet in greetings):
        return random.choice(greeting_responses)

    # Fallback for anything else
    return random.choice(general_fallbacks)

# --- Streamlit UI ---
st.set_page_config(page_title="Bunya Chatbot", page_icon="🤖")
st.title("Bunya Stock Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

def send_message():
    user_input = st.session_state.input_box.strip()
    if user_input:
        st.session_state.messages.append({"sender": "You", "text": user_input})
        bot_reply = get_bunya_response(user_input)
        st.session_state.messages.append({"sender": "Bunya", "text": bot_reply})
        st.session_state.input_box = ""

# Display chat history
for msg in st.session_state.messages:
    if msg["sender"] == "You":
        st.markdown(f"**You:** {msg['text']}")
    else:
        st.markdown(f"**Bunya:** {msg['text']}")

# Input box with callback
st.text_input(
    "Type your message here...", 
    key="input_box", 
    on_change=send_message
)
