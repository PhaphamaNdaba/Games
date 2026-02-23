🍸 Club Assistant – Booking & Menu Chatbot
Overview
The Club Assistant is a web-based chatbot designed for nightclubs, lounges, and restaurants. It allows customers to book tables, view menus, and request human assistance through an interactive chat interface.
The system demonstrates how conversational interfaces can improve customer experience while reducing manual workload for staff.
This project was built as a portfolio-ready full-stack web application using modern web technologies and is designed with future monetisation and platform integrations in mind.
Key Features
💬 Chat-based User Interface
📅 Table Booking System
🍔 Food, Drinks & VIP Menu Display
👤 Human Agent Handoff
📱 Mobile-Responsive UI
🔌 API-based Architecture (Frontend ↔ Backend)
How the System Works (High Level)
User Interaction
Users interact with the chatbot via a web interface. They can:
Type messages (e.g. 1, 2, 3)
Click quick-action buttons
Ask questions in natural language
Chatbot Flow
The chatbot responds using rule-based logic:
1 → Book a Table
2 → View Menu
3 → Talk to a Human
If the message doesn’t match a predefined command, it is processed by a simple intent detection layer.
Menu System
Menu data is stored in a JSON file
Categories include:
Food
Drinks
Bottles
VIP Packages
Menu is fetched via a backend API and dynamically rendered in the UI
Booking System
Users submit booking details (date, time, guests, contact info)
Data is validated and stored in a database
A booking reference number is generated
Human Handoff
When users request a human agent:
Their details and message are stored
Staff can view requests in an internal inbox
Designed for future WhatsApp / phone call follow-up
Technology Stack
Frontend
HTML5
CSS3 (Responsive Design)
Vanilla JavaScript
Chat-style UI with dynamic DOM updates
Backend
Python (Flask)
REST API architecture
JSON-based responses
Database
SQLite
SQLAlchemy ORM
Stores:
Bookings
Human agent messages
API Endpoints (Simplified)
Endpoint	Method	Description
/	GET	Main chatbot UI
/api/chat	POST	Chatbot intent handling
/api/menu	GET	Fetch menu data
/api/book	POST	Create table booking
/api/handoff	POST	Request human agent
/api/agent/inbox	GET	View agent requests
Design Principles
Separation of concerns (UI, logic, data)
Scalable architecture
Beginner-friendly but production-aware
Extensible for real-world use
Future Improvements & Monetisation Potential
WhatsApp Business API integration
Instagram DM integration
Admin dashboard for clubs
AI-powered intent detection (NLP)
Subscription-based SaaS model for clubs
Multi-venue support
Payment integration for deposits
Use Cases
Nightclubs
Lounges
Restaurants
Event venues
VIP table bookings
Why This Project Matters
This project demonstrates:
Full-stack development skills
Real-world problem solving
API-based system design
User experience thinking
Commercial and business awareness
It is suitable for real deployment, not just academic demonstration.
