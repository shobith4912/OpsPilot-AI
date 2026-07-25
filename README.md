# OpsPilot AI

AI-powered Customer Operations Assistant using Google Gemini AI.

# Overview

OpsPilot AI is an intelligent customer operations platform that automates the analysis, classification, routing, and processing of customer service requests.

The system leverages Google's Gemini AI to understand incoming customer requests, determine intent and urgency, and decide whether requests can be automatically processed or require human review.



# Features #

#  AI Analysis

- Gemini AI Integration
- Intent Classification
- Urgency Detection
- Confidence Scoring
- AI Reason Generation

# Decision Engine

- Confidence Threshold
- Auto Processing
- Human Review Routing

# Business Rules

- Billing → Finance
- Complaint → Customer Care
- Technical → Technical Support

# Workflow Automation

- Billing Workflow
- Complaint Workflow
- Technical Workflow
- Automatic Ticket Generation
- Customer Response Generation

# Human Review

- Pending Review Queue
- Approve Requests
- Reject Requests

# Dashboard

- Total Requests
- Auto Processed
- Pending Review
- Human Reviewed
- Intent Distribution
- Urgency Distribution
- Department Workload
- Recent Requests

# File Upload

- TXT
- PDF
- DOCX

# Database

- SQLite
- Request History
- Analytics



# System Architecture

Customer Request

↓

File Upload / Text Input

↓

Gemini AI Analyzer

↓

Intent • Urgency • Confidence

↓

Business Rules

↓

Decision Engine

↓

Auto Process OR Human Review

↓

Workflow Engine / Human Review Queue

↓

SQLite Database

↓

Dashboard

---

# Tech Stack

Python 3.11

Streamlit

Google Gemini API

SQLite

Pandas

Plotly

PyMuPDF

python-docx

dotenv



#  Project Structure


OpsPilot-AI/
│
├── agents/
├── database/
├── decision_engine/
├── models/
├── utils/
├── workflows/
├── app.py
├── requirements.txt
└── README.md






# Future Enhancements

Email Notifications

Role-based Authentication

REST API

Cloud Deployment

LLM Fine-tuning

Analytics Dashboard

Audit Logging



# Author

Shobith Kommaddi

Vellore Institute of Technology

B.Tech CSE (Data Science)

