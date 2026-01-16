"""
Data Models for Airline Reservation Parser
Contains configuration and reservation data structures
"""

from typing import Dict, List, Optional, Any, Set


class AirlineConfig:
    """Configuration for airline-specific parsing rules"""
    
    def __init__(self, name: str = "Generic"):
        self.name = name
        self.custom_patterns: Dict[str, List[str]] = {}
        self.field_aliases: Dict[str, List[str]] = {}  # Alternative names for fields
        self.table_headers: Dict[str, List[str]] = {}  # Expected table headers
        self.required_fields: Set[str] = set()
        
    def add_pattern(self, field: str, pattern: str):
        """Add a custom pattern for a field"""
        if field not in self.custom_patterns:
            self.custom_patterns[field] = []
        self.custom_patterns[field].append(pattern)
    
    def add_alias(self, field: str, alias: str):
        """Add an alternative name for a field"""
        if field not in self.field_aliases:
            self.field_aliases[field] = []
        self.field_aliases[field].append(alias)


class AirlineReservation:
    """Data model for airline reservation information"""
    
    def __init__(self):
        self.passenger_name: Optional[str] = None
        self.pnr_number: Optional[str] = None
        self.booking_reference: Optional[str] = None
        self.confirmation_number: Optional[str] = None
        self.group_name: Optional[str] = None
        
        # Flight details
        self.departure_airport: Optional[str] = None
        self.arrival_airport: Optional[str] = None
        self.departure_date: Optional[str] = None
        self.departure_time: Optional[str] = None
        self.arrival_date: Optional[str] = None
        self.arrival_time: Optional[str] = None
        self.flight_number: Optional[str] = None
        self.airline: Optional[str] = None
        
        # Passenger details
        self.seat_number: Optional[str] = None
        self.ticket_number: Optional[str] = None
        self.booking_class: Optional[str] = None
        self.baggage_allowance: Optional[str] = None
        
        # Additional info
        self.total_amount: Optional[str] = None
        self.payment_method: Optional[str] = None
        self.email: Optional[str] = None
        self.phone: Optional[str] = None
        
    def to_dict(self) -> Dict[str, Any]:
        """Convert reservation to dictionary"""
        return {
            'passenger_name': self.passenger_name,
            'group_name': self.group_name,
            'pnr_number': self.pnr_number,
            'booking_reference': self.booking_reference,
            'confirmation_number': self.confirmation_number,
            'flight_details': {
                'airline': self.airline,
                'flight_number': self.flight_number,
                'departure': {
                    'airport': self.departure_airport,
                    'date': self.departure_date,
                    'time': self.departure_time
                },
                'arrival': {
                    'airport': self.arrival_airport,
                    'date': self.arrival_date,
                    'time': self.arrival_time
                }
            },
            'passenger_details': {
                'seat_number': self.seat_number,
                'ticket_number': self.ticket_number,
                'booking_class': self.booking_class,
                'baggage_allowance': self.baggage_allowance
            },
            'payment_info': {
                'total_amount': self.total_amount,
                'payment_method': self.payment_method
            },
            'contact_info': {
                'email': self.email,
                'phone': self.phone
            }
        }
    
    def __str__(self) -> str:
        """String representation"""
        return f"""
Airline Reservation Details:
========================
Passenger: {self.passenger_name}
Group: {self.group_name}
PNR: {self.pnr_number}
Booking Reference: {self.booking_reference}

Flight Information:
- Airline: {self.airline}
- Flight: {self.flight_number}
- From: {self.departure_airport} ({self.departure_date} {self.departure_time})
- To: {self.arrival_airport} ({self.arrival_date} {self.arrival_time})
- Seat: {self.seat_number}
- Class: {self.booking_class}

Contact: {self.email} | {self.phone}
Total Amount: {self.total_amount}
"""
