import torch
import joblib

from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification
)

# ----------------------------
# Load DistilBERT Queue Model
# ----------------------------

tokenizer = AutoTokenizer.from_pretrained(
    "models/final_distilbert_model"
)

queue_model = AutoModelForSequenceClassification.from_pretrained(
    "models/final_distilbert_model"
)

label_encoder = joblib.load(
    "models/label_encoder.pkl"
)

# ----------------------------
# Load Priority Model
# ----------------------------

priority_model = joblib.load(
    "models/priority_model.pkl"
)

# ----------------------------
# Team Mapping
# ----------------------------

TEAM_MAPPING = {
    "Technical Support": "Tech Team",
    "IT Support": "IT Team",
    "Billing and Payments": "Finance Team",
    "Customer Service": "Customer Success Team",
    "Returns and Exchanges": "Operations Team",
    "Product Support": "Product Team",
    "Sales and Pre-Sales": "Sales Team",
    "General Inquiry": "Customer Success Team",
    "Human Resources": "HR Team",
    "Service Outages and Maintenance": "Infrastructure Team"
}

# ----------------------------
# SLA Mapping
# ----------------------------

SLA_MAPPING = {
    "critical": "1 Hour",
    "high": "4 Hours",
    "medium": "24 Hours",
    "low": "72 Hours"
}

# ----------------------------
# DistilBERT Prediction
# ----------------------------

def predict_queue(ticket_text):

    inputs = tokenizer(
        ticket_text,
        return_tensors="pt",
        truncation=True,
        padding=True,
        max_length=256
    )

    with torch.no_grad():
        outputs = queue_model(**inputs)

    predicted_class = outputs.logits.argmax(dim=1).item()

    queue = label_encoder.inverse_transform(
        [predicted_class]
    )[0]

    return queue

# ----------------------------
# Main Routing Function
# ----------------------------

def route_ticket(ticket_text):

    text = ticket_text.lower()

    # Login / Authentication
    if any(word in text for word in [
        "login",
        "log in",
        "password",
        "authentication",
        "access denied",
        "unable to access",
        "sign in"
    ]):
        queue = "Technical Support"

    # Billing
    elif any(word in text for word in [
        "billing",
        "payment",
        "charged",
        "invoice",
        "refund",
        "subscription"
    ]):
        queue = "Billing and Payments"

    # Returns & Exchanges
    elif any(word in text for word in [
        "return",
        "replacement",
        "replace",
        "exchange",
        "defective",
        "damaged"
    ]):
        queue = "Returns and Exchanges"

    # Sales
    elif any(word in text for word in [
        "pricing",
        "price",
        "quotation",
        "quote",
        "license",
        "licensing",
        "demo",
        "enterprise plan"
    ]):
        queue = "Sales and Pre-Sales"

    # HR
    elif any(word in text for word in [
        "leave policy",
        "employee benefits",
        "insurance",
        "payroll",
        "salary",
        "hr"
    ]):
        queue = "Human Resources"

    # Outages
    elif any(word in text for word in [
        "server down",
        "outage",
        "downtime",
        "service unavailable"
    ]):
        queue = "Service Outages and Maintenance"

    # DistilBERT Fallback
    else:
        queue = predict_queue(ticket_text)

    priority = priority_model.predict(
        [ticket_text]
    )[0]

    team = TEAM_MAPPING.get(
        queue,
        "Default Team"
    )

    sla = SLA_MAPPING.get(
        str(priority).lower(),
        "24 Hours"
    )

    return {
        "queue": queue,
        "priority": priority,
        "team": team,
        "sla": sla
    }