
###### In this project use your own openai key of you own account
#  AI-Powered BDC Automation System

This project is a smart lead processing API built with FastAPI, integrating OpenAI GPT to automatically classify and prioritize inbound leads for car dealerships' Business Development Centers (BDC).

## What It Does

- Automatically classifies incoming leads (e.g., Hot Lead, Cold Lead, Service Request, Trade-In).
- Uses natural language understanding to interpret unstructured customer messages.
- Returns confidence scores and recommended next actions for each lead.
- Easily pluggable into CRM or BDC software as a microservice.


## Powered By

- FastAPI – Lightweight Python web framework for high-performance APIs.
- OpenAI GPT – AI model to extract intent and classify lead type.
- uvicorn – ASGI server to run the FastAPI app.
- python-dotenv – For managing environment variables like API keys.


## Project Structure

ai-bdc-automation/
├── main.py                # FastAPI app entrypoint
├── openai\_handler.py      # Handles GPT communication
├── lead\_classifier.py     # Business logic to classify leads
├── .env                   # Your secrets file (not committed)
├── requirements.txt       # Project dependencies
└── README.md              # Project overview and setup guide


## 🚀 Setup & Run Locally

### 1. Clone the repository
git clone https://github.com/yourusername/ai-bdc-automation.git
cd ai-bdc-automation

### 2. Create a virtual environment

python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate


### 3. Install dependencies

pip install -r requirements.txt


### 4. Create a `.env` file

Create a file named `.env` in the root of the project and add the following:

OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx


>  Make sure there are no quotes, no spaces, and only one line.

### 5. Start the FastAPI server

uvicorn main:app --reload


Visit your API docs at: [http://localhost:8000/docs](http://localhost:8000/docs)


## 📫 Example API Request

### Endpoint

```http
POST /classify_lead
```

### Example JSON Payload

```json
{
  "name": "Samantha Ray",
  "email": "sam.ray@example.com",
  "message": "I'm interested in trading my 2020 Accord for an SUV."
}
```

### Response

```json
{
  "lead_type": "Hot Lead",
  "confidence": 0.93,
  "recommended_action": "Forward to Sales BDC"
}
```


## 💡 Future Improvements

* Integrate with Twilio, HubSpot, or other CRM systems.
* Auto-respond to leads with personalized messages.
* Store lead classification results in a database.
* Generate daily digest summaries for dealership managers.
