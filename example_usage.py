"""
Example usage of the Airline PDF Parser - Now Flexible for Any Airline!
"""

from airline_parser import (
    AirlinePDFParser, 
    parse_airline_pdf,
    parse_airline_file,
    AirlineConfig,
    create_airline_config,
    parse_with_debug
)
from airline_configs import get_config_for_airline, create_custom_config
import json
from pathlib import Path


def example_single_pdf():
    """Example 1: Parse a single PDF file (generic - works with any airline)"""
    print("Example 1: Parse Single PDF (Generic)")
    print("-" * 50)
    
    # Replace with your actual PDF path
    pdf_path = "sample_booking.pdf"
    
    try:
        # Method 1: Using convenience function (automatic detection)
        reservation_data = parse_airline_pdf(pdf_path)
        print(json.dumps(reservation_data, indent=2))
        
        # Method 2: Using parser class directly
        parser = AirlinePDFParser()
        reservation = parser.parse_pdf(pdf_path)
        print(reservation)  # Uses __str__ method
        
    except FileNotFoundError:
        print(f"PDF file not found: {pdf_path}")
        print("Please provide a valid airline reservation PDF")
    except Exception as e:
        print(f"Error: {str(e)}")


def example_specific_airline():
    """Example 2: Parse with airline-specific configuration"""
    print("\nExample 2: Parse with Airline-Specific Config")
    print("-" * 50)
    
    pdf_path = "qantas_booking.pdf"
    
    try:
        # Get configuration for specific airline
        config = get_config_for_airline("Qantas")
        
        # Parse with airline-specific patterns
        parser = AirlinePDFParser(config)
        reservation = parser.parse_pdf(pdf_path)
        
        print(f"Airline: {reservation.airline}")
        print(f"PNR: {reservation.pnr_number}")
        print(f"Passenger: {reservation.passenger_name}")
        print(f"Flight: {reservation.flight_number}")
        
    except FileNotFoundError:
        print(f"PDF file not found: {pdf_path}")
    except Exception as e:
        print(f"Error: {str(e)}")


def example_multiple_pdfs():
    """Example 3: Parse multiple PDF files from different airlines"""
    print("\nExample 3: Parse Multiple PDFs")
    print("-" * 50)
    
    # List of PDF files to parse (can be from different airlines)
    pdf_files = [
        "qantas_booking.pdf",
        "emirates_booking.pdf",
        "united_booking.pdf"
    ]
    
    parser = AirlinePDFParser()
    reservations = parser.parse_multiple_pdfs(pdf_files)
    
    for i, reservation in enumerate(reservations, 1):
        print(f"\n--- Reservation {i} ---")
        print(f"Airline: {reservation.airline}")
        print(f"Passenger: {reservation.passenger_name}")
        print(f"PNR: {reservation.pnr_number}")
        print(f"Flight: {reservation.flight_number}")
        print(f"Route: {reservation.departure_airport} → {reservation.arrival_airport}")


def example_custom_patterns():
    """Example 4: Add custom patterns for unknown airline format"""
    print("\nExample 4: Custom Patterns for Unknown Airline")
    print("-" * 50)
    
    pdf_path = "unknown_airline_booking.pdf"
    
    try:
        # Create custom configuration
        config = create_custom_config("Unknown Airline")
        
        # Add custom patterns specific to this airline's format
        config.add_pattern('pnr', r'Ref\s*Number[:\s]*([A-Z0-9]{6})')
        config.add_pattern('name', r'Traveler[:\s]*([A-Z][a-zA-Z\s\.]+)')
        
        # Add field aliases if they use different terminology
        config.add_alias('departure_airport', 'Origin')
        config.add_alias('arrival_airport', 'Destination')
        
        # Parse with custom configuration
        parser = AirlinePDFParser(config)
        reservation = parser.parse_pdf(pdf_path)
        
        print(f"PNR: {reservation.pnr_number}")
        print(f"Passenger: {reservation.passenger_name}")
        
    except FileNotFoundError:
        print(f"PDF file not found: {pdf_path}")
    except Exception as e:
        print(f"Error: {str(e)}")


def example_screenshot_ocr():
    """Example 5: Parse booking information from a screenshot using OCR"""
    print("\nExample 5: Parse Screenshot with OCR")
    print("-" * 50)
    
    # Can be PNG, JPG, JPEG, etc.
    screenshot_path = "booking_screenshot.png"
    
    try:
        # Parse screenshot directly - OCR automatically applied
        reservation_data = parse_airline_file(screenshot_path)
        
        print("Extracted from Screenshot:")
        print(f"Passenger: {reservation_data['passenger_name']}")
        print(f"PNR: {reservation_data['pnr_number']}")
        print(f"Flight: {reservation_data['flight_details']['flight_number']}")
        print(f"Route: {reservation_data['flight_details']['departure']['airport']} → "
              f"{reservation_data['flight_details']['arrival']['airport']}")
        
    except ImportError as e:
        print("OCR not available. Install tesseract:")
        print("  Windows: https://github.com/UB-Mannheim/tesseract/wiki")
        print("  Mac: brew install tesseract")
        print("  Linux: sudo apt install tesseract-ocr")
        print("  Then: pip install pytesseract")
    except FileNotFoundError:
        print(f"Screenshot not found: {screenshot_path}")
    except Exception as e:
        print(f"Error: {str(e)}")


def example_mixed_files():
    """Example 6: Parse mix of PDFs and screenshots"""
    print("\nExample 6: Parse Mix of PDFs and Screenshots")
    print("-" * 50)
    
    files = [
        "booking1.pdf",
        "booking_screenshot.png",
        "booking2.jpg",
        "booking3.pdf"
    ]
    
    parser = AirlinePDFParser()
    
    for file_path in files:
        print(f"\nProcessing: {file_path}")
        try:
            reservation = parser.parse_file(file_path)
            print(f"  ✓ {reservation.passenger_name} - {reservation.pnr_number}")
        except FileNotFoundError:
            print(f"  ✗ File not found")
        except Exception as e:
            print(f"  ✗ Error: {str(e)}")


def example_debug_mode():
    """Example 7: Debug mode to see extracted text and tables"""
    print("\nExample 7: Debug Mode")
    print("-" * 50)
    
    pdf_path = "sample_booking.pdf"
    
    try:
        # Parse with debug information
        reservation_data, extracted_text, tables = parse_with_debug(pdf_path)
        
        print("Extracted Reservation Data:")
        print(json.dumps(reservation_data, indent=2))
        
        print("\n--- Raw Extracted Text (first 500 chars) ---")
        print(extracted_text[:500])
        
        print(f"\n--- Found {len(tables)} table(s) in PDF ---")
        for i, table in enumerate(tables, 1):
            print(f"\nTable {i} ({len(table)} rows):")
            for row in table[:3]:  # Show first 3 rows
                print(row)
        
    except FileNotFoundError:
        print(f"PDF file not found: {pdf_path}")
    except Exception as e:
        print(f"Error: {str(e)}")


def example_extract_specific_fields():
    """Example 8: Extract and process specific fields"""
    print("\nExample 8: Extract Specific Fields")
    print("-" * 50)
    
    pdf_path = "sample_booking.pdf"
    
    try:
        reservation_data = parse_airline_pdf(pdf_path)
        
        # Access specific fields
        print(f"Passenger Name: {reservation_data['passenger_name']}")
        print(f"PNR Number: {reservation_data['pnr_number']}")
        print(f"Flight Number: {reservation_data['flight_details']['flight_number']}")
        print(f"Departure: {reservation_data['flight_details']['departure']['airport']}")
        print(f"Arrival: {reservation_data['flight_details']['arrival']['airport']}")
        print(f"Seat: {reservation_data['passenger_details']['seat_number']}")
        print(f"Email: {reservation_data['contact_info']['email']}")
        
    except FileNotFoundError:
        print(f"PDF file not found: {pdf_path}")
    except Exception as e:
        print(f"Error: {str(e)}")


def example_save_to_json():
    """Example 9: Save extracted data to JSON file"""
    print("\nExample 9: Save to JSON")
    print("-" * 50)
    
    pdf_path = "sample_booking.pdf"
    output_json = "extracted_reservation.json"
    
    try:
        reservation_data = parse_airline_pdf(pdf_path)
        
        # Save to JSON file
        with open(output_json, 'w') as f:
            json.dump(reservation_data, f, indent=2)
        
        print(f"Reservation data saved to: {output_json}")
        
    except FileNotFoundError:
        print(f"PDF file not found: {pdf_path}")
    except Exception as e:
        print(f"Error: {str(e)}")


def example_batch_processing():
    """Example 10: Batch process all PDFs in a directory"""
    print("\nExample 10: Batch Processing")
    print("-" * 50)
    
    # Directory containing PDF files
    pdf_directory = Path("./pdf_bookings")
    
    if not pdf_directory.exists():
        print(f"Directory not found: {pdf_directory}")
        print("Creating example directory structure...")
        return
    
    # Find all PDF files
    pdf_files = list(pdf_directory.glob("*.pdf"))
    
    if not pdf_files:
        print("No PDF files found in directory")
        return
    
    parser = AirlinePDFParser()
    results = []
    
    for pdf_file in pdf_files:
        print(f"\nProcessing: {pdf_file.name}")
        try:
            reservation = parser.parse_pdf(str(pdf_file))
            results.append({
                'filename': pdf_file.name,
                'data': reservation.to_dict()
            })
            print(f"✓ Successfully parsed {pdf_file.name}")
        except Exception as e:
            print(f"✗ Error parsing {pdf_file.name}: {str(e)}")
    
    # Save all results to a single JSON file
    if results:
        with open('all_reservations.json', 'w') as f:
            json.dump(results, f, indent=2)
        print(f"\n{len(results)} reservations saved to all_reservations.json")


def main():
    """Run all examples"""
    print("Airline PDF Parser - Flexible for Any Airline!")
    print("=" * 50)
    
    # Uncomment the examples you want to run:
    
    # example_single_pdf()
    # example_specific_airline()
    # example_multiple_pdfs()
    # example_custom_patterns()
    # example_screenshot_ocr()           # NEW - Parse screenshots!
    # example_mixed_files()              # NEW - Mix of PDFs & images
    # example_debug_mode()
    # example_extract_specific_fields()
    # example_save_to_json()
    # example_batch_processing()
    
    print("\nTo run examples, uncomment them in the main() function")


if __name__ == "__main__":
    main()
    # example_multiple_pdfs()
    # example_extract_specific_fields()
    # example_save_to_json()
    # example_batch_processing()
    
    print("\n" + "=" * 50)
    print("To use the parser:")
    print("1. Place your airline reservation PDF(s) in this directory")
    print("2. Uncomment the example functions above")
    print("3. Update the PDF file paths in the examples")
    print("4. Run: python example_usage.py")
    print("\nOr use from command line:")
    print("python airline_parser.py your_booking.pdf")


if __name__ == "__main__":
    main()
