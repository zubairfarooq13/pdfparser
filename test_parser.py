"""
Test script for the Qantas PDF booking
"""
from airline_parser import AirlinePDFParser
import json

# PDF file name
pdf_file = "stage.qantasgrouptravel.com_Notification_NotificationPageByMessageIdView__messageId=84e2a831-8a31-44fc-9459-b3d30071b23f.pdf"

print("=" * 70)
print("TESTING AIRLINE PDF PARSER WITH QANTAS BOOKING")
print("=" * 70)

# Create parser and parse the PDF
parser = AirlinePDFParser()
reservation = parser.parse_pdf(pdf_file)

# Display results in a readable format
print("\n📋 BOOKING INFORMATION:")
print("-" * 70)
print(f"Passenger Name:        {reservation.passenger_name or 'Not found'}")
print(f"Group Name:            {reservation.group_name or 'Not found'}")
print(f"PNR Number:            {reservation.pnr_number or 'Not found'}")
print(f"Booking Reference:     {reservation.booking_reference or 'Not found'}")

print("\n✈️  FLIGHT DETAILS:")
print("-" * 70)
print(f"Airline:               {reservation.airline or 'Not found'}")
print(f"Flight Number:         {reservation.flight_number or 'Not found'}")
print(f"From:                  {reservation.departure_airport or 'Not found'}")
print(f"To:                    {reservation.arrival_airport or 'Not found'}")
print(f"Departure Date:        {reservation.departure_date or 'Not found'}")
print(f"Departure Time:        {reservation.departure_time or 'Not found'}")
print(f"Arrival Date:          {reservation.arrival_date or 'Not found'}")
print(f"Arrival Time:          {reservation.arrival_time or 'Not found'}")

print("\n👤 PASSENGER DETAILS:")
print("-" * 70)
print(f"Seat Number:           {reservation.seat_number or 'Not found'}")
print(f"Ticket Number:         {reservation.ticket_number or 'Not found'}")
print(f"Booking Class:         {reservation.booking_class or 'Not found'}")

print("\n💰 PAYMENT INFO:")
print("-" * 70)
print(f"Total Amount:          {reservation.total_amount or 'Not found'}")

print("\n📞 CONTACT INFO:")
print("-" * 70)
print(f"Email:                 {reservation.email or 'Not found'}")
print(f"Phone:                 {reservation.phone or 'Not found'}")

print("\n" + "=" * 70)
print("JSON OUTPUT:")
print("=" * 70)
print(json.dumps(reservation.to_dict(), indent=2))

print("\n✅ Test completed!")
