# ⚡ VoltSense AI

### AI-Powered Electricity Bill Analysis and Energy Usage Assistant

VoltSense AI is an AI-powered web application that helps users understand and compare their electricity bills. It uses Google's Gemini AI to extract information from uploaded bills, explain changes in electricity consumption, read meter images, and provide practical energy-saving suggestions.

## 🚀 Features

- **Electricity Bill Extraction:** Upload previous and current electricity bills in PDF or image format and extract important details using Gemini AI.
- **Bill Comparison:** Compare electricity units, bill amounts, readings, and charges.
- **AI Bill Investigation:** Get AI-generated explanations for changes between two bills.
- **Meter Reading Comparison:** Compare a reading extracted from a meter photo with the reading shown on the current bill.
- **Next Bill Estimation:** Estimate the next bill using a simple calculation based on previous consumption and the current effective rate.
- **Energy-Saving Advisor:** Receive practical suggestions to reduce electricity usage.
- **Smart Usage Investigator:** Estimate appliance-wise monthly electricity consumption and cost using user-entered details.
- **Complaint Assistant:** Generate an editable electricity complaint draft.
- **Regional Language Assistant:** Ask questions and receive responses in English, Telugu, or Hindi.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language and application logic |
| Streamlit | Builds the web interface and dashboard |
| Google Gemini AI | Bill and meter-image extraction, explanations, and recommendations |
| Google Gen AI SDK | Connects the Python application to Gemini |
| Pandas | Organises and processes usage data |
| Plotly Express | Creates interactive charts |
| HTML and CSS | Customises the interface and visual theme |
| Python-dotenv | Loads environment variables from the `.env` file |

## 🧠 How It Works

1. The user opens the VoltSense AI web application.
2. The user uploads previous and current electricity bills.
3. Gemini AI extracts relevant information from the uploaded documents.
4. The application displays the extracted details for review and correction.
5. Python calculates differences in electricity consumption and bill amounts.
6. Plotly displays the comparison through interactive charts.
7. Gemini AI provides explanations and energy-saving suggestions when requested.
8. The user can also explore appliance usage estimates, meter-reading comparisons, and regional-language assistance.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/VoltSense-AI.git
```

Replace `YOUR-USERNAME` with your GitHub username.

### 2. Open the project folder

```bash
cd VoltSense-AI
```

### 3. Install the required packages

```bash
pip install -r requirements.txt
```

### 4. Configure your Gemini API key

Create a `.env` file in the project folder and add:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Replace the placeholder with your own Gemini API key. Keep this file private and do not upload it to GitHub.

### 5. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 📁 Project Structure

```text
VoltSense-AI/
│
├── app.py              # Main Streamlit application
├── requirements.txt    # Required Python packages
├── README.md           # Project documentation
├── .gitignore          # Files excluded from Git
└── .env                # Private API key (not uploaded)
```

## 🔐 API Configuration

VoltSense AI uses the Google Gemini API. You need a valid Gemini API key to use the AI-powered features.

Get an API key from [Google AI Studio](https://aistudio.google.com/).

Store your key in the `.env` file. Never publish your API key or commit it to a public repository.

## 📌 Important Notes

- This project focuses on electricity bills.
- Bill extraction and meter-image reading depend on the information visible in the uploaded files.
- The next-bill estimate is a basic mathematical projection, not a trained machine-learning forecast.
- Appliance usage and cost figures are estimates based on user-entered values.
- AI-generated explanations and suggestions should be checked against the actual bill and applicable electricity-provider information.

## 👩‍💻 Project

**Project Name:** VoltSense AI  
**Category:** Artificial Intelligence / Energy Management  
**Interface:** Streamlit Web Application  
**AI Integration:** Google Gemini API

---

*VoltSense AI — Understand Your Electricity. Make Smarter Energy Decisions.*