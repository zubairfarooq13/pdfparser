"""
Constants and Data for Airline PDF Parser
Contains patterns, airline codes, airport codes, and field aliases
"""

# Comprehensive regex patterns for different fields
EXTRACTION_PATTERNS = {
    'pnr': [
        r'PNR[:\s]*([A-Z0-9]{5,8})',
        r'Booking\s*(?:Reference|Code|Number|ID)[:\s]*([A-Z0-9]{5,10})',
        r'Record\s*Locator[:\s]*([A-Z0-9]{5,8})',
        r'Confirmation[:\s]*(?:Number|Code|ID)?[:\s]*([A-Z0-9]{5,10})',
        r'Reservation[:\s]*(?:Number|Code|ID)?[:\s]*([A-Z0-9]{5,10})',
        r'Reference[:\s]*(?:Number|Code)?[:\s]*([A-Z0-9]{5,10})',
    ],
    'name': [
        r'Passenger[:\s]*(?:Name)?[:\s]*([A-Z][a-zA-Z\s\.]+?)(?:\n|\s{2,}|\()',
        r'Name[:\s]*([A-Z][a-zA-Z\s\.]+?)(?:\n|\s{2,}|\()',
        r'(?:Mr\.|Ms\.|Mrs\.|Dr\.)\s*([A-Z][a-zA-Z\s\.]+)',
        r'Travell?er[:\s]*([A-Z][a-zA-Z\s\.]+?)(?:\n|\s{2,})',
        r'Guest[:\s]*(?:Name)?[:\s]*([A-Z][a-zA-Z\s\.]+?)(?:\n|\s{2,})',
    ],
    'flight_number': [
        r'(?:^|\s)([A-Z]{2}\d{2,4})(?:[A-Z]|\s|$)',
        r'Flight[:\s]*(?:Number|No\.?|#)?[:\s]*([A-Z]{2}[\s-]?\d{2,4})',
        r'\b([A-Z]{2}\d{4})\b',
        r'([A-Z]{2}\s*\d{3,4})',
        r'([A-Z0-9]{2}[-\s]\d{3,4})',
    ],
    'seat': [
        r'Seat[:\s]*(?:Number|No\.?|#)?[:\s]*(\d{1,2}[A-FHJK])',
        r'Seat[:\s]*(\d{1,2}[A-FHJK])',
        r'(\d{1,2}[A-FHJK])\s*(?:Seat|Window|Aisle)',
    ],
    'airport_code': [
        r'\(([A-Z]{3})\)',
        r'\b([A-Z]{3})\b',
        r'(?:From|To|Depart|Arrive|Origin|Destination)[:\s]*([A-Z]{3})',
    ],
    'date': [
        r'(\d{2}[A-Za-z]{3}\d{2})(?=\d{2}:\d{2})',
        r'(\d{2}[A-Za-z]{3}\d{2,4})',
        r'(\d{1,2}[-/\.]\d{1,2}[-/\.]\d{2,4})',
        r'(\d{2,4}[-/\.]\d{1,2}[-/\.]\d{1,2})',
        r'(\d{1,2}\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{4})',
        r'((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{1,2},?\s+\d{4})',
    ],
    'time': [
        r'(\d{1,2}:\d{2}\s*(?:AM|PM|am|pm|hrs)?)',
        r'(\d{4})(?:\s*(?:hrs|hours))?',  # 1430 format
    ],
    'email': [
        r'(?:Email|E-mail)[:\s]*([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})',
        r'([a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})',
    ],
    'phone': [
        r'(?:Phone|Tel|Mobile|Contact)[:\s]*([\d\s\-\+\(\)]{10,})',
        r'(\+?\d{1,3}[-.\s]?\(?\d{2,4}\)?[-.\s]?\d{3,4}[-.\s]?\d{4})',
    ],
    'ticket_number': [
        r'Ticket[:\s]*(?:Number|No\.?|#)?[:\s]*(\d{10,14})',
        r'E-Ticket[:\s]*(?:Number|No\.?|#)?[:\s]*(\d{10,14})',
        r'Ticket[:\s]*(\d{3}[-\s]?\d{10})',
    ],
    'amount': [
        r'Grand\s*Total[:\s]*(?:A\$|USD|EUR|GBP|INR|₹|\$|€|£|Rs\.?)?\s*([\d,]+\.?\d{0,2})',
        r'(?:Total|Amount|Fare|Price|Cost|Payment)[:\s]*(?:A\$|USD|EUR|GBP|INR|₹|\$|€|£|Rs\.?)?\s*([\d,]+\.?\d{0,2})',
        r'(?:A\$|USD|EUR|GBP|INR|₹|\$|€|£|Rs\.?)\s*([\d,]+\.\d{2})',
    ],
    'class': [
        r'(?:Cabin|Class|Booking\s*Class)[:\s]*(Economy|Business|First|Premium|Basic|Comfort)',
        r'Class[:\s]*(Economy|Business|First|Premium|Basic|Comfort)',
        r'\b(Economy|Business|First|Premium)\s*Class\b',
    ],
    'group_name': [
        r'Group\s*(?:name|Name|NAME)[:\s]*([A-Z][A-Z0-9\s]+?)(?:\n|\s{2,})',
    ],
    'airline_name': [
        r'(Qantas|Emirates|United|Delta|American|British|Lufthansa|Air\s+France|Singapore|Qatar|Etihad|Air\s+India|IndiGo|Vistara|SpiceJet|Go\s+First|Alaska|Southwest|JetBlue|Spirit|Frontier|Air\s+Canada|WestJet|Ryanair|EasyJet|Norwegian|Turkish|KLM|Swiss|Austrian|Iberia|TAP|SAS|Finnair|ANA|JAL|Korean|Asiana|Cathay|Thai|Malaysia|Vietnam|Garuda)(?:\s*Airways?|\s*Airlines?)?',
    ],
    'baggage': [
        r'Baggage[:\s]*(?:Allowance)?[:\s]*([\d]+\s*(?:kg|KG|Kg|lbs?|pieces?))',
        r'([\d]+\s*(?:kg|KG|Kg))\s*(?:checked|baggage)',
    ],
}

# Field aliases - different airlines use different names for same fields
FIELD_ALIASES = {
    'pnr': ['booking reference', 'confirmation', 'record locator', 'reservation number', 'booking code'],
    'name': ['passenger name', 'traveler', 'guest name', 'customer name'],
    'flight_number': ['flight no', 'flight #', 'flight', 'service number'],
    'seat': ['seat number', 'seat no', 'seat assignment'],
    'departure_airport': ['from', 'origin', 'departure', 'depart from'],
    'arrival_airport': ['to', 'destination', 'arrival', 'arrive at'],
    'departure_date': ['depart date', 'travel date', 'date of travel'],
    'ticket_number': ['ticket no', 'e-ticket', 'ticket #'],
    'total_amount': ['total', 'amount', 'fare', 'price', 'payment', 'grand total'],
    'booking_class': ['cabin', 'class', 'travel class', 'service class'],
}

# Airline IATA codes to full names
AIRLINE_CODES = {
    # Major US carriers
    'AA': 'American Airlines',
    'UA': 'United Airlines',
    'DL': 'Delta Air Lines',
    'WN': 'Southwest Airlines',
    'AS': 'Alaska Airlines',
    'B6': 'JetBlue Airways',
    'NK': 'Spirit Airlines',
    'F9': 'Frontier Airlines',
    
    # European carriers
    'BA': 'British Airways',
    'LH': 'Lufthansa',
    'AF': 'Air France',
    'KL': 'KLM',
    'IB': 'Iberia',
    'AZ': 'ITA Airways',
    'LX': 'Swiss',
    'OS': 'Austrian Airlines',
    'SK': 'SAS',
    'AY': 'Finnair',
    'FR': 'Ryanair',
    'U2': 'EasyJet',
    
    # Middle Eastern carriers
    'EK': 'Emirates',
    'QR': 'Qatar Airways',
    'EY': 'Etihad Airways',
    'SV': 'Saudia',
    'MS': 'EgyptAir',
    'TK': 'Turkish Airlines',
    
    # Asian carriers
    'SQ': 'Singapore Airlines',
    'CX': 'Cathay Pacific',
    'NH': 'ANA',
    'JL': 'Japan Airlines',
    'KE': 'Korean Air',
    'OZ': 'Asiana Airlines',
    'TG': 'Thai Airways',
    'MH': 'Malaysia Airlines',
    'GA': 'Garuda Indonesia',
    'VN': 'Vietnam Airlines',
    'PR': 'Philippine Airlines',
    
    # Indian carriers
    'AI': 'Air India',
    '6E': 'IndiGo',
    'UK': 'Vistara',
    'SG': 'SpiceJet',
    'G8': 'Go First',
    'IX': 'Air India Express',
    
    # Australian carriers
    'QF': 'Qantas',
    'VA': 'Virgin Australia',
    'JQ': 'Jetstar',
    
    # Canadian carriers
    'AC': 'Air Canada',
    'WS': 'WestJet',
    
    # Latin American carriers
    'AM': 'Aeromexico',
    'LA': 'LATAM',
    'CM': 'Copa Airlines',
    
    # African carriers
    'SA': 'South African Airways',
    'ET': 'Ethiopian Airlines',
    'KQ': 'Kenya Airways',
}

# Known airport codes worldwide
KNOWN_AIRPORTS = {
    # Australia
    'SYD', 'MEL', 'PER', 'BNE', 'ADL', 'CNS', 'OOL', 'DRW', 'HBA', 'CBR',
    # US
    'JFK', 'LAX', 'ORD', 'DFW', 'ATL', 'DEN', 'SFO', 'SEA', 'LAS', 'MCO',
    'EWR', 'BOS', 'IAH', 'PHX', 'MIA', 'IAD', 'MSP', 'DTW', 'PHL', 'LGA',
    # Europe
    'LHR', 'CDG', 'FRA', 'AMS', 'MAD', 'BCN', 'FCO', 'MXP', 'MUC', 'VIE',
    'ZRH', 'CPH', 'OSL', 'ARN', 'HEL', 'DUB', 'BRU', 'LIS', 'PRG', 'WAW',
    # Middle East
    'DXB', 'DOH', 'AUH', 'RUH', 'JED', 'CAI', 'TLV', 'AMM', 'KWI', 'BAH',
    # Asia
    'SIN', 'HKG', 'NRT', 'ICN', 'BKK', 'KUL', 'MNL', 'CGK', 'DEL', 'BOM',
    'BLR', 'MAA', 'CCU', 'HYD', 'PVG', 'PEK', 'CAN', 'HND', 'TPE', 'KIX',
    # Canada
    'YYZ', 'YVR', 'YUL', 'YYC', 'YEG',
    # Latin America
    'MEX', 'GRU', 'EZE', 'BOG', 'LIM', 'SCL', 'PTY',
    # Africa
    'JNB', 'CPT', 'NBO', 'ADD', 'LOS', 'ACC',
    # Oceania
    'AKL', 'CHC', 'WLG', 'NAN', 'PPT',
}

# Common words that might match 3-letter pattern but are not airports
EXCLUDED_WORDS = {
    'THE', 'AND', 'FOR', 'NOT', 'YOU', 'ARE', 'ALL', 'CAN', 'ONE', 'TWO',
    'JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC',
    'PDF', 'USD', 'EUR', 'GBP', 'INR', 'AUD', 'CAD', 'SGD', 'HKD',
    'PAGE', 'DATE', 'TIME', 'DAY', 'SUN', 'MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT',
    'YES', 'VIA', 'PER', 'NEW', 'OLD', 'AGE', 'TAX', 'NET', 'REF', 'ADD',
}

# Multiple itinerary patterns for different PDF layouts
ITINERARY_PATTERNS = [
    r'Itinerary.*?([A-Z]{2}\d{4}).*?(\d{2}[A-Za-z]{3}\d{2})(\d{2}:\d{2}).*?(\d{2}[A-Za-z]{3}\d{2})(\d{2}:\d{2})',
    r'Flight\s*Details.*?([A-Z]{2}\d{4}).*?(\d{2}[A-Za-z]{3}\d{2,4}).*?(\d{2}:\d{2}).*?(\d{2}[A-Za-z]{3}\d{2,4}).*?(\d{2}:\d{2})',
    r'Travel\s*Information.*?([A-Z]{2}\d{4}).*?(\d{1,2}[-/]\d{1,2}[-/]\d{2,4}).*?(\d{1,2}:\d{2}).*?(\d{1,2}[-/]\d{1,2}[-/]\d{2,4}).*?(\d{1,2}:\d{2})',
]

# Supported image file extensions for OCR
IMAGE_EXTENSIONS = {'.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff', '.webp'}
