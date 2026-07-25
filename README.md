#  OpsPilot AI

 AI-Powered Customer Operations Assistant using Google Gemini AI

OpsPilot AI is an intelligent customer operations platform that automates the analysis, classification, routing, and processing of customer service requests using **Google Gemini AI**. It combines AI-powered decision making with business rules and workflow automation to improve operational efficiency.

---

# Features

# AI-Powered Analysis
- Intent Classification
- Urgency Detection
- Confidence Scoring
- AI-generated Reasoning
- Google Gemini API Integration

# Decision Engine
- Automatic Processing for high-confidence requests
- Human Review for low-confidence requests
- Configurable confidence threshold

#Business Rules Engine
Automatically routes requests to the correct department.

| Intent | Department |
|---------|------------|
| Billing | Finance |
| Complaint | Customer Relations |
| Technical | Technical Support |

#  Workflow Automation

Supported workflows:

- Billing Workflow
- Complaint Workflow
- Technical Workflow

Each workflow automatically generates:

- Ticket ID
- Assigned Department
- Customer Response
- Processing Status



# Human Review Queue

Low-confidence requests are automatically routed to a Human Review Queue.

Features:

- View pending requests
- Approve requests
- Reject requests
- Automatic dashboard updates



# Dashboard

The dashboard provides real-time operational insights.

# KPI Cards

- Total Requests
- Auto Processed
- Pending Review
- Human Reviewed

# Analytics

- Requests by Intent
- Requests by Urgency
- Requests by Department
- Recent Requests



# File Upload Support

Supports customer requests from:

- TXT
- PDF
- DOCX



#  System Architecture


                Customer Request
                       │
         ┌─────────────┴─────────────┐
         │                           │
   Text Input                 File Upload
         │                           │
         └─────────────┬─────────────┘
                       ▼
                File Reader
                       ▼
              Gemini AI Analyzer
                       ▼
      Intent • Urgency • Confidence
                       ▼
            Business Rules Engine
                       ▼
             Decision Engine
            ┌────────┴────────┐
            ▼                 ▼
     Auto Process      Human Review
            │                 │
            ▼                 ▼
     Workflow Router   Human Review Queue
            │          ┌───────────────┐
            ▼          ▼               ▼
      Ticket      Approve        Reject
            │          │               │
            └──────────┴───────────────┘
                       ▼
                SQLite Database
                       ▼
                  Dashboard
```

---

#  Project Structure

```text
OpsPilot-AI/
│
├── agents/
├── database/
├── decision_engine/
├── human_review/
├── models/
├── utils/
├── workflows/
│
├── app.py
├── README.md
├── requirements.txt
└── .gitignore
```



#  Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend |
| Streamlit | User Interface |
| Google Gemini API | AI Analysis |
| SQLite | Database |
| Pandas | Data Processing |
| Plotly | Dashboard Charts |
| PyMuPDF | PDF Processing |
| python-docx | DOCX Processing |


#  Future Enhancements

- Email Notifications
- REST API
- Cloud Deployment
- Role-Based Authentication
- Audit Logs
- Multi-LLM Support
- Advanced Analytics



#  Author

Shobith Kommaddi

B.Tech Computer Science (Data Science)

Vellore Institute of Technology



# 📄 License

This project was developed for educational and demonstration purposes.
