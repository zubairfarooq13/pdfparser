# Airline Reservation PDF Parser

A flexible and modular Python system to parse airline reservation PDFs and extract booking information from any airline, regardless of format differences. Now with OCR support for screenshots!

## Features

- **Universal Format Support**: Parse PDFs from any airline with different structures and layouts
- **OCR Support**: Extract information from screenshots and image-based PDFs
- **Modular Architecture**: Clean separation of concerns for easy maintenance
- **Extract Key Information**:
  - Passenger name and group name
  - PNR/Booking reference/Confirmation number
  - Flight number and airline
  - Departure and arrival airports
  - Departure and arrival dates/times
  - Seat number and booking class
  - Ticket number and baggage allowance
  - Contact information (email, phone)
  - Payment details

- **Flexible Parsing**: 
  - 4 extraction strategies (custom patterns, standard patterns, fuzzy matching, table extraction)
  - 150+ regex patterns for different field formats
  - Fuzzy matching with field aliases (60% threshold)
  - Table extraction from PDFs
  - OCR fallback for image-based PDFs
  
- **Extensive Databases**:
  - 50+ airline codes
  - 100+ airport codes  
  - Field aliases for different naming conventions
  
- **Batch Processing**: Parse multiple PDFs and images at once
- **JSON Export**: Export extracted data to JSON format
- **Easy to Use**: Simple API with both function and class-based approaches

## Project Structure

```
pdfparse/
├── airline_parser.py      # Main parser with extraction logic
├── constants.py           # All patterns, airline codes, airport codes, aliases
├── models.py             # Data models (AirlineConfig, AirlineReservation)
├── ocr_handler.py        # OCR functionality for images and screenshots
├── airline_configs.py    # Pre-built airline-specific configurations
├── example_usage.py      # 10 usage examples including OCR
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## Installation

1. **Install required packages**:
```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install pdfplumber python-dateutil Pillow pytesseract
```

2. **For OCR Support** (optional but recommended):
   - **Windows**: Download and install Tesseract from [UB-Mannheim/tesseract](https://github.com/UB-Mannheim/tesseract/wiki)
   - **Mac**: `brew install tesseract`
   - **Linux**: `sudo apt install tesseract-ocr`

## Quick Start

### Command Line Usage

Parse a PDF file:
```bash
python airline_parser.py your_booking.pdf
```

Parse a screenshot:
```bash
python airline_parser.py booking_screenshot.png
```

### Python Usage

#### Method 1: Simple Function Call
```python
from airline_parser import parse_airline_file

# Parse PDF and get dictionary
reservation_data = parse_airline_file("booking.pdf")
print(reservation_data['passenger_name'])
print(reservation_data['pnr_number'])

# Parse screenshot
reservation_data = parse_airline_file("booking_screenshot.png")
```

#### Method 2: Using Parser Class
```python
from airline_parser import AirlinePDFParser

# Create parser instance
parser = AirlinePDFParser()

# Parse PDF
reservation = parser.parse_pdf("booking.pdf")

# Access data
print(reservation.passenger_name)
print(reservation.pnr_number)
print(reservation.flight_number)
print(reservation.departure_airport)
print(reservation.seat_number)

# Convert to dictionary
data = reservation.to_dict()
```

#### Method 3: Batch Processing
```python
from airline_parser import AirlinePDFParser

parser = AirlinePDFParser()
pdf_files = ["booking1.pdf", "booking2.pdf", "booking3.pdf"]

reservations = parser.parse_multiple_pdfs(pdf_files)

for reservation in reservations:
    print(f"{reservation.passenger_name} - {reservation.pnr_number}")
```

## Example Output

```json
{
  "passenger_name": "John Doe",
  "pnr_number": "ABC123",
  "booking_reference": "ABC123",
  "confirmation_number": null,
  "flight_details": {
    "airline": "United Airlines",
    "flight_number": "UA1234",
    "departure": {
      "airport": "JFK",
      "date": "15/01/2026",
      "time": "10:30 AM"
    },
    "arrival": {
      "airport": "LAX",
      "date": "15/01/2026",
      "time": "2:45 PM"
    }
  },
  "passenger_details": {
    "seat_number": "12A",
    "ticket_number": "0162345678901",
    "booking_class": "Economy",
    "baggage_allowance": null
  },
  "payment_info": {
    "total_amount": "450.00",
    "payment_method": null
  },
  "contact_info": {
    "email": "john.doe@example.com",
    "phone": "+1-555-123-4567"
  }
}
```

## Advanced Usage

### Save to JSON File
```python
import json
from airline_parser import parse_airline_pdf

reservation_data = parse_airline_pdf("booking.pdf")

with open("reservation.json", "w") as f:
    json.dump(reservation_data, f, indent=2)
```

### Process All PDFs in Directory
```python
from pathlib import Path
from airline_parser import AirlinePDFParser

pdf_dir = Path("./bookings")
pdf_files = list(pdf_dir.glob("*.pdf"))

parser = AirlinePDFParser()
reservations = parser.parse_multiple_pdfs([str(f) for f in pdf_files])

print(f"Processed {len(reservations)} bookings")
```

### Custom Processing
```python
from airline_parser import AirlinePDFParser

parser = AirlinePDFParser()
reservation = parser.parse_pdf("booking.pdf")

# Check if international flight
if reservation.departure_airport and reservation.arrival_airport:
    print(f"Flight route: {reservation.departure_airport} → {reservation.arrival_airport}")

# Check departure date
if reservation.departure_date:
    print(f"Departure: {reservation.departure_date} at {reservation.departure_time}")
```

## Modular Architecture

The parser is organized into separate modules for better maintainability:

### Core Modules

- **`airline_parser.py`**: Main parsing engine with extraction logic
  - `AirlinePDFParser` class with 4 extraction strategies
  - Smart extraction methods with fallback mechanisms
  - PDF and image file handling

- **`constants.py`**: All static data and patterns
  - `EXTRACTION_PATTERNS`: 150+ regex patterns for different fields
  - `FIELD_ALIASES`: 60+ alternative field names
  - `AIRLINE_CODES`: 50+ airline code-to-name mappings
  - `KNOWN_AIRPORTS`: 100+ airport codes worldwide
  - `EXCLUDED_WORDS`: Common words to filter out
  - `ITINERARY_PATTERNS`: Patterns for different itinerary layouts
  - `IMAGE_EXTENSIONS`: Supported image formats

- **`models.py`**: Data structures
  - `AirlineConfig`: Configuration for airline-specific parsing
  - `AirlineReservation`: Data model for reservation details

- **`ocr_handler.py`**: OCR functionality
  - `OCRHandler` class for text extraction from images
  - Image preprocessing methods
  - Support for PIL Image objects and file paths

- **`airline_configs.py`**: Pre-built configurations
  - Airline-specific patterns and aliases
  - Easy-to-use config functions for major airlines

### Extending the Parser

#### Add Custom Patterns (constants.py)
```python
# Add to EXTRACTION_PATTERNS dictionary
EXTRACTION_PATTERNS['custom_field'] = [
    r'Custom\s*Field[:\s]*([A-Z0-9]+)',
]
```

#### Create Custom OCR Handler (ocr_handler.py)
```python
from ocr_handler import OCRHandler

handler = OCRHandler()
text = handler.extract_text_from_image("screenshot.png")
```

#### Use Airline-Specific Config
```python
from airline_configs import get_qantas_config
from airline_parser import AirlinePDFParser

config = get_qantas_config()
parser = AirlinePDFParser(config)
reservation = parser.parse_file("qantas_booking.pdf")
```

## Supported Airlines

The parser is designed to work with any airline's booking format. It includes airline code mappings for:

- **US Carriers**: American (AA), United (UA), Delta (DL), Southwest (WN), Alaska (AS), JetBlue (B6), Spirit (NK), Frontier (F9)
- **European**: British Airways (BA), Lufthansa (LH), Air France (AF), KLM (KL), Iberia (IB), Swiss (LX), Austrian (OS), SAS (SK), Finnair (AY), Ryanair (FR), EasyJet (U2)
- **Middle East**: Emirates (EK), Qatar (QR), Etihad (EY), Turkish (TK), Saudia (SV)
- **Asian**: Singapore (SQ), Cathay Pacific (CX), ANA (NH), JAL (JL), Korean Air (KE), Thai (TG), Malaysia (MH)
- **Indian**: Air India (AI), IndiGo (6E), Vistara (UK), SpiceJet (SG), Go First (G8)
- **Australian**: Qantas (QF), Virgin Australia (VA), Jetstar (JQ)
- **Canadian**: Air Canada (AC), WestJet (WS)
- And 50+ more airlines...

## Customization

### Adding Custom Patterns

```python
from models import AirlineConfig
from airline_parser import AirlinePDFParser

# Create custom config
config = AirlineConfig("CustomAirline")
config.add_pattern('pnr', r'Reference:\s*([A-Z0-9]{6})')
config.add_alias('departure_airport', 'Origin')

# Use custom config
parser = AirlinePDFParser(config)
reservation = parser.parse_file("booking.pdf")
```

### Adding Airline Codes

Edit `constants.py` and add to the `AIRLINE_CODES` dictionary:
```python
AIRLINE_CODES = {
    # ... existing codes ...
    'XX': 'Your Airline Name',
}
```

## Troubleshooting

### No Data Extracted from PDF
- Ensure the PDF is text-based (not a scanned image)
- For image-based PDFs or screenshots, OCR will be used automatically
- Install Tesseract OCR for screenshot support
- Check if the PDF format is standard

### OCR Not Working
- Verify Tesseract is installed: `tesseract --version`
- Install pytesseract: `pip install pytesseract`
- Windows users: Add Tesseract to PATH or specify path

### Incorrect Data
- PDF formats vary by airline - use airline-specific configs
- Adjust patterns in `constants.py` or create custom config
- Check extracted text with `parser.get_extracted_text()`

### Performance Issues
- For large batches, process files in chunks
- Consider multiprocessing for parallel processing
- OCR is slower than text extraction - optimize image resolution

## Dependencies

- **pdfplumber>=0.10.0**: PDF text and table extraction
- **python-dateutil**: Date parsing and manipulation
- **Pillow>=10.0.0**: Image processing
- **pytesseract>=0.3.10**: OCR for screenshots (optional)

## File Structure

```
pdfparse/
├── airline_parser.py      # Main parser with extraction logic
├── constants.py           # All patterns, codes, and static data
├── models.py             # AirlineConfig and AirlineReservation classes
├── ocr_handler.py        # OCR functionality for images
├── airline_configs.py    # Pre-built airline configurations
├── example_usage.py       # Usage examples
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Contributing

To add support for additional airlines or PDF formats:

1. Collect sample PDFs
2. Identify unique patterns
3. Add regex patterns to `PATTERNS` dictionary
4. Test with various PDF formats

## License

This project is open source and available for personal and commercial use.

## Support

For issues or questions, please check:
- Verify PDF is readable and text-based
- Check pattern matching in regex
- Review example usage files
- Ensure all dependencies are installed

## Future Enhancements

- Multi-language support
- OCR for scanned PDFs
- Machine learning-based extraction
- Database integration
- Web interface
- API endpoint
- Support for e-ticket PDFs
