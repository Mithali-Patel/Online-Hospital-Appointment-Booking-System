import json
import boto3
import uuid
from datetime import datetime, timezone

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table("HospitalAppointments")
sns = boto3.client("sns")

SNS_TOPIC_ARN = "arn:aws:sns:us-east-1:630300238176:HospitalAppointmentAlerts:e61f6569-d918-4734-8c5b-dd493de75eb2"  


def lambda_handler(event, context):
    try:
        body = json.loads(event["body"])
        required = ["name", "email", "phone", "doctor", "date", "time", "reason"]
        if any(not body.get(key) for key in required):
            raise ValueError("All fields are required")

        appointment_id = str(uuid.uuid4())
        appointment = {
            "appointmentId": appointment_id,
            "name": body["name"],
            "email": body["email"],
            "phone": body["phone"],
            "doctor": body["doctor"],
            "date": body["date"],
            "time": body["time"],
            "reason": body["reason"],
            "status": "Pending",
            "createdAt": datetime.now(timezone.utc).isoformat()
        }

        table.put_item(Item=appointment)
        message = (
            f"New Hospital Appointment Booked!\n\n"
            f"Booking ID: {appointment_id}\n"
            f"Patient Name: {appointment['name']}\n"
            f"Email: {appointment['email']}\n"
            f"Phone: {appointment['phone']}\n"
            f"Doctor: {appointment['doctor']}\n"
            f"Date & Time: {appointment['date']} at {appointment['time']}\n"
            f"Reason: {appointment['reason']}"
        )

        sns.publish(
            TopicArn="arn:aws:sns:us-east-1:630300238176:HospitalAppointmentAlerts",
            Subject="New Hospital Appointment Confirmation",
            Message=message
        )

        return {
            "statusCode": 201,
            "headers": {
                "Content-Type": "application/json",
                "Access-Control-Allow-Origin": "*"
            },
            "body": json.dumps({
                "message": "Appointment booked successfully",
                "appointmentId": appointment_id
            })
        }

    except Exception as e:
        return {
            "statusCode": 400,
            "headers": {
                "Content-Type": "application/json",
                "Access-Control-Allow-Origin": "*"
            },
            "body": json.dumps({"error": str(e)})
        }