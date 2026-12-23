# 🏥 Online Hospital Appointment Booking System

## 📌 Project Overview
The Online Hospital Appointment Booking System is a cloud-based web application developed using AWS services. It allows patients to book doctor appointments online without visiting the hospital physically for appointment registration.

## 🎯 Project Objectives
- Provide online doctor appointment booking.
- Display doctor details and specializations.
- Collect patient information.
- Store appointment records securely in AWS DynamoDB.
- Provide appointment confirmation.
- Monitor application activities using AWS CloudWatch.

## 🛠️ Technologies Used

### Frontend
- HTML
- CSS
- JavaScript

### Backend
- Python
- AWS Lambda

### AWS Services
1. Amazon S3 – Website Hosting
2. Amazon CloudFront – Content Delivery
3. Amazon API Gateway – API Management
4. AWS Lambda – Backend Processing
5. Amazon DynamoDB – Database
6. Amazon SNS – Email Notifications
7. AWS IAM – Access Management
8. Amazon CloudWatch – Monitoring

## ⚙️ Project Workflow

1. Patient opens the hospital website.
2. Patient views available doctors.
3. Patient selects a doctor.
4. Patient enters appointment details.
5. API Gateway receives the booking request.
6. AWS Lambda processes the request.
7. DynamoDB stores appointment information.
8. SNS sends appointment notifications.

## 📂 Project Structure

```text
Online-Hospital-Appointment-Booking-System/
│
├── frontend/
│   └── index.html
│
├── backend/
│   └── lambda_function.py
│
├── screenshots/
│
├── README.md
└── .gitignore
```

## 🚀 Deployment
The frontend is hosted using Amazon S3 and delivered through CloudFront. The backend is deployed using AWS Lambda and API Gateway.

## 📸 Project Screenshots
Add your website screenshots in the screenshots folder.

## 🔮 Future Enhancements
- Patient login and registration.
- Doctor login dashboard.
- Appointment cancellation.
- Real-time doctor availability.
- Online payment integration.
- Appointment status tracking.

## 👩‍💻 Project Information
**Project Name:** Online Hospital Appointment Booking System

**Domain:** Cloud Computing

**Platform:** Amazon Web Services (AWS)

**Programming Language:** Python, JavaScript

**Database:** Amazon DynamoDB

## Conclusion
This project demonstrates how AWS cloud services can be integrated to develop a scalable online hospital appointment booking application.
