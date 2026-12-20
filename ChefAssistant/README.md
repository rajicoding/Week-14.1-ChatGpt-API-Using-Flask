# 🍳 Chef Assistant – Your Last-Minute Kitchen Helper!

### An AI-Powered Conversational Cooking Assistant

**From Ingredients to Recipes with Generative AI**

## 📌 Project Overview

Chef Assistant is an AI-powered conversational cooking application that helps users discover recipes based on the ingredients available in their kitchen.

Powered by Google's Gemini API, the application understands natural language ingredient inputs, identifies available and unavailable ingredients, and generates suitable recipe suggestions across Spanish, Asian, and Indian cuisines.

The goal is to make last-minute cooking easier by turning everyday kitchen ingredients into recipe ideas.

## ✨ Key Features

- **Natural Language Input:** Accepts ingredients through conversational text.
- **Ingredient Extraction:** Identifies available and unavailable ingredients along with their quantities using NLP.
- **Ingredient Normalization:** Handles variations in ingredient names and quantities.
- **Generative AI Recipe Creation:** Uses Google Gemini to generate context-aware recipe suggestions.
- **Multi-Cuisine Suggestions:** Generates recipes across Spanish, Asian, and Indian cuisines.
- **Structured Recipe Output:** Provides ingredient lists, quantities, preparation time, cooking time, servings, and step-by-step instructions.
- **Input Moderation:** Includes a moderation check to handle inappropriate inputs.

## 🔄 Application Workflow

1. User enters available ingredients through the web interface.
2. Gemini processes the conversational input and extracts structured ingredient information.
3. Available and unavailable ingredients are identified.
4. The application generates suitable recipes based on the extracted information.
5. Generated recipes are displayed through the Flask web interface.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Generative AI | Google Gemini API |
| AI Concepts | Generative AI, NLP |
| Backend | Flask |
| Frontend | HTML, CSS |
| Data Format | JSON |
| Environment Management | Python-dotenv |

## 🏗️ Project Structure

```text
ChefAssistant/
│
├── app.py
├── config.py
├── requirements.txt
├── .python-version
├── .gitignore
├── .env.example
│
├── services/
│   └── gemini_service.py
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│   └── css/
│       └── style.css
│
├── notebooks/
│   ├── Development/
│   │   └── chef assistant-End to End System.ipynb
│   │
│   ├── Testing/
│   │
│   └── utils.py
│
└── reports/
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to the project directory

```bash
cd ChefAssistant
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Replace the placeholder with your own Gemini API key.

### 6. Run the application

```bash
python app.py
```

Open the local URL displayed in the terminal in your browser.

## 🧪 Testing and Evaluation

The application was evaluated through separate ingredient extraction and recipe generation test cases.

### Ingredient Extraction Evaluation

- Test cases: 17
- Available ingredient name F1 score: 1.00
- Unavailable ingredient name F1 score: 1.00
- Available ingredient quantity accuracy: 100%
- Unavailable ingredient quantity accuracy: 100%
- Ingredient classification: 100%
- Valid JSON responses: 17/17

### Recipe Generation Evaluation

- Test cases: 5
- Recipes generated: 15
- JSON validity: 5/5
- Ingredient accuracy: 100%
- Quantity accuracy: 83.33%
- Unavailable ingredient violations: 0
- Recipe suitability: 93.33%

*These results represent the specific evaluation test cases and do not guarantee performance for every possible input.*

## 🔮 Future Enhancements

- Display generated recipes in individual recipe cards.
- Improve recipe presentation with cuisine tags, preparation time, cooking time, and servings.
- Enhance the interface with a more interactive user experience.
- Further improve recipe recommendations.

## ⚠️ Disclaimer

This application is developed strictly for educational and demonstration purposes only. It is not intended for commercial use.

## 👩‍💻 Author

**Raja Rajeswari**

GitHub: [rajicoding](https://github.com/rajicoding)

---

⭐ If you find this project interesting, feel free to explore the repository!