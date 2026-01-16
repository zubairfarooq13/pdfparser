"""
Airline Reservation PDF Parser
Extracts key information from airline reservation PDFs including passenger details,
flight information, booking reference, and more.

Now modularized for better code organization:
- constants.py: All patterns, airline codes, airport codes
- ocr_handler.py: OCR functionality for screenshots
- models.py: Data models (AirlineConfig, AirlineReservation)
- airline_parser.py: Main parser logic
"""

import re
from datetime import datetime
from typing import Dict, List, Optional, Any, Tuple
import pdfplumber
from difflib import SequenceMatcher
from pathlib import Path

# Import from modular files
from models import AirlineConfig, AirlineReservation
from constants import (
    EXTRACTION_PATTERNS,
    FIELD_ALIASES,
    AIRLINE_CODES,
    KNOWN_AIRPORTS,
    EXCLUDED_WORDS,
    ITINERARY_PATTERNS,
    IMAGE_EXTENSIONS
)
from ocr_handler import OCRHandler, is_ocr_available




class AirlinePDFParser:
    """Flexible parser for airline reservation PDFs from any airline"""
    
    def __init__(self, config: Optional[AirlineConfig] = None):
        self.reservation = AirlineReservation()
        self.config = config or AirlineConfig()
        self.extracted_text = ""
        self.tables = []
        self.ocr_handler = OCRHandler()
    
    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """Extract all text and tables from PDF file, with OCR fallback for images"""
        text = ""
        try:
            with pdfplumber.open(pdf_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
                    else:
                        # Try OCR if no text extracted (image-based PDF)
                        if page.images:
                            try:
                                # Convert page to image and OCR
                                img = page.to_image(resolution=300)
                                pil_img = img.original
                                ocr_text = self.ocr_handler.extract_text_from_pil_image(pil_img)
                                if ocr_text:
                                    text += ocr_text + "\n"
                            except Exception as ocr_error:
                                print(f"Warning: OCR failed on page: {str(ocr_error)}")
                    
                    # Extract tables
                    tables = page.extract_tables()
                    if tables:
                        for table in tables:
                            self.tables.append(table)
                            # Add table content to text for pattern matching
                            for row in table:
                                if row:
                                    text += " ".join([str(cell) if cell else "" for cell in row]) + "\n"
        except Exception as e:
            raise Exception(f"Error reading PDF: {str(e)}")
        
        return text
    
    def fuzzy_match(self, text: str, target: str, threshold: float = 0.6) -> bool:
        """Check if text fuzzy matches target"""
        text_lower = text.lower()
        target_lower = target.lower()
        ratio = SequenceMatcher(None, text_lower, target_lower).ratio()
        return ratio >= threshold
    
    def find_field_with_alias(self, text: str, field_name: str) -> Optional[str]:
        """Find field value using aliases and fuzzy matching"""
        aliases = FIELD_ALIASES.get(field_name, [])
        all_names = [field_name] + aliases
        
        for alias in all_names:
            # Try direct pattern matching
            pattern = rf'{alias}[:\s]+([^\n]+?)(?:\n|\s{{2,}}|$)'
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()
            
            # Try fuzzy matching for field labels in text
            lines = text.split('\n')
            for i, line in enumerate(lines):
                if self.fuzzy_match(line, alias):
                    # Check next line or same line for value
                    if ':' in line:
                        parts = line.split(':', 1)
                        if len(parts) == 2:
                            return parts[1].strip()
                    elif i + 1 < len(lines):
                        return lines[i + 1].strip()
        
        return None
    
    def extract_with_pattern(self, text: str, patterns: List[str]) -> Optional[str]:
        """Try multiple regex patterns and return first match"""
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.MULTILINE)
            if match:
                result = match.group(1).strip()
                # Clean up common artifacts
                result = re.sub(r'\s{2,}', ' ', result)
                return result
        return None
    
    def extract_all_matches(self, text: str, patterns: List[str]) -> List[str]:
        """Extract all matches for given patterns"""
        matches = []
        for pattern in patterns:
            found = re.findall(pattern, text, re.IGNORECASE | re.MULTILINE)
            matches.extend(found)
        return matches
    
    def extract_from_tables(self, field_name: str) -> Optional[str]:
        """Extract field value from PDF tables"""
        if not self.tables:
            return None
        
        aliases = [field_name] + FIELD_ALIASES.get(field_name, [])
        
        for table in self.tables:
            if not table:
                continue
            
            # Check each row
            for row in table:
                if not row:
                    continue
                
                # Check if any cell matches field aliases
                for i, cell in enumerate(row):
                    if not cell:
                        continue
                    
                    cell_str = str(cell).strip()
                    for alias in aliases:
                        if self.fuzzy_match(cell_str, alias, threshold=0.7):
                            # Value might be in next cell or next row
                            if i + 1 < len(row) and row[i + 1]:
                                return str(row[i + 1]).strip()
                            # Check next row same column
                            row_idx = table.index(row)
                            if row_idx + 1 < len(table) and table[row_idx + 1][i]:
                                return str(table[row_idx + 1][i]).strip()
        
        return None
    
    def smart_extract(self, text: str, field_name: str, patterns: List[str]) -> Optional[str]:
        """Intelligent extraction using multiple strategies"""
        # Strategy 1: Use custom patterns from config if available
        if field_name in self.config.custom_patterns:
            result = self.extract_with_pattern(text, self.config.custom_patterns[field_name])
            if result:
                return result
        
        # Strategy 2: Use standard patterns
        result = self.extract_with_pattern(text, patterns)
        if result:
            return result
        
        # Strategy 3: Try field aliases with fuzzy matching
        result = self.find_field_with_alias(text, field_name)
        if result:
            return result
        
        # Strategy 4: Try extracting from tables
        result = self.extract_from_tables(field_name)
        if result:
            return result
        
        return None
    
    def parse_file(self, file_path: str) -> AirlineReservation:
        """Parse PDF or image file (screenshot) with flexible strategies"""
        file_path_obj = Path(file_path)
        file_ext = file_path_obj.suffix.lower()
        
        # Check if it's an image file using constants
        if file_ext in IMAGE_EXTENSIONS:
            # Extract text from image using OCR
            text = self.ocr_handler.extract_text_from_image(file_path)
            self.extracted_text = text
        else:
            # Extract text and tables from PDF
            text = self.extract_text_from_pdf(file_path)
            self.extracted_text = text
        
        # Continue with extraction
        return self._extract_reservation_data(text)
        return self._extract_reservation_data(text)
    
    def parse_pdf(self, pdf_path: str) -> AirlineReservation:
        """Main parsing method with flexible strategies (PDF files)"""
        # Extract text and tables from PDF
        text = self.extract_text_from_pdf(pdf_path)
        self.extracted_text = text
        
        # Extract reservation data
        return self._extract_reservation_data(text)
    
    def _extract_reservation_data(self, text: str) -> AirlineReservation:
        """Extract reservation data from text using flexible strategies"""
        # Extract each field using smart extraction (tries multiple strategies)
        self.reservation.pnr_number = self.smart_extract(text, 'pnr', EXTRACTION_PATTERNS['pnr'])
        self.reservation.passenger_name = self.smart_extract(text, 'name', EXTRACTION_PATTERNS['name'])
        self.reservation.flight_number = self.smart_extract(text, 'flight_number', EXTRACTION_PATTERNS['flight_number'])
        self.reservation.seat_number = self.smart_extract(text, 'seat', EXTRACTION_PATTERNS['seat'])
        self.reservation.email = self.smart_extract(text, 'email', EXTRACTION_PATTERNS['email'])
        self.reservation.phone = self.smart_extract(text, 'phone', EXTRACTION_PATTERNS['phone'])
        self.reservation.ticket_number = self.smart_extract(text, 'ticket_number', EXTRACTION_PATTERNS['ticket_number'])
        self.reservation.total_amount = self.smart_extract(text, 'total_amount', EXTRACTION_PATTERNS['amount'])
        self.reservation.booking_class = self.smart_extract(text, 'booking_class', EXTRACTION_PATTERNS['class'])
        self.reservation.group_name = self.smart_extract(text, 'group_name', EXTRACTION_PATTERNS['group_name'])
        self.reservation.baggage_allowance = self.smart_extract(text, 'baggage', EXTRACTION_PATTERNS['baggage'])
        
        # Try to extract airline name using smart extraction
        airline_name = self.smart_extract(text, 'airline_name', EXTRACTION_PATTERNS['airline_name'])
        if airline_name:
            self.reservation.airline = airline_name
        
        # Try multiple itinerary patterns for different layouts
        itinerary_found = False
        for pattern in ITINERARY_PATTERNS:
            itinerary_match = re.search(pattern, text, re.DOTALL)
            if itinerary_match:
                # Use itinerary data if found (more reliable)
                if not self.reservation.flight_number:
                    self.reservation.flight_number = itinerary_match.group(1)
                self.reservation.departure_date = itinerary_match.group(2)
                self.reservation.departure_time = itinerary_match.group(3)
                self.reservation.arrival_date = itinerary_match.group(4)
                self.reservation.arrival_time = itinerary_match.group(5)
                itinerary_found = True
                break
        
        if not itinerary_found:
            # Fallback: Extract dates and times separately
            dates = self.extract_all_matches(text, EXTRACTION_PATTERNS['date'])
            times = self.extract_all_matches(text, EXTRACTION_PATTERNS['time'])
            
            # Try to match dates with times based on proximity
            if len(dates) >= 1:
                self.reservation.departure_date = dates[0]
            if len(dates) >= 2:
                self.reservation.arrival_date = dates[1]
            elif len(dates) == 1:
                # Same day flight possibility
                self.reservation.arrival_date = dates[0]
            
            if len(times) >= 1:
                self.reservation.departure_time = times[0]
            if len(times) >= 2:
                self.reservation.arrival_time = times[1]
        
        # Extract airport codes with improved filtering
        airport_codes = self.extract_all_matches(text, EXTRACTION_PATTERNS['airport_code'])
        
        # Filter and prioritize airport codes
        filtered_codes = []
        for code in airport_codes:
            if code in KNOWN_AIRPORTS:
                filtered_codes.append(code)
            elif code not in EXCLUDED_WORDS and len(code) == 3 and code.isupper():
                # Might be valid airport code not in our database
                filtered_codes.append(code)
        
        # Remove duplicates while preserving order
        seen = set()
        airport_codes = [x for x in filtered_codes if not (x in seen or seen.add(x))]
        
        if len(airport_codes) >= 1:
            self.reservation.departure_airport = airport_codes[0]
        if len(airport_codes) >= 2:
            self.reservation.arrival_airport = airport_codes[1]
        
        # Try to extract airline name from flight number if not already found
        if not self.reservation.airline and self.reservation.flight_number:
            airline_code = re.match(r'([A-Z]{2})', self.reservation.flight_number)
            if airline_code:
                self.reservation.airline = self._get_airline_name(airline_code.group(1))
        
        return self.reservation
    
    def _get_airline_name(self, code: str) -> str:
        """Convert airline code to name using constants"""
        return AIRLINE_CODES.get(code.upper(), code)
    
    def parse_multiple_files(self, file_paths: List[str]) -> List[AirlineReservation]:
        """Parse multiple PDF or image files"""
        reservations = []
        for file_path in file_paths:
            try:
                parser = AirlinePDFParser(self.config)
                reservation = parser.parse_file(file_path)
                reservations.append(reservation)
            except Exception as e:
                print(f"Error parsing {file_path}: {str(e)}")
        return reservations
    
    def parse_multiple_pdfs(self, pdf_paths: List[str]) -> List[AirlineReservation]:
        """Parse multiple PDF files (backward compatible)"""
        return self.parse_multiple_files(pdf_paths)
    
    def get_extracted_text(self) -> str:
        """Return the extracted text for debugging/analysis"""
        return self.extracted_text
    
    def get_tables(self) -> List[List[List[str]]]:
        """Return extracted tables for debugging/analysis"""
        return self.tables


def parse_airline_file(file_path: str, config: Optional[AirlineConfig] = None) -> Dict[str, Any]:
    """
    Convenience function to parse an airline PDF or image file (screenshot) and return dictionary
    
    Args:
        file_path: Path to the PDF or image file (PNG, JPG, etc.)
        config: Optional AirlineConfig for custom parsing rules
        
    Returns:
        Dictionary containing extracted reservation information
    """
    parser = AirlinePDFParser(config)
    reservation = parser.parse_file(file_path)
    return reservation.to_dict()


def parse_airline_pdf(pdf_path: str, config: Optional[AirlineConfig] = None) -> Dict[str, Any]:
    """
    Convenience function to parse an airline PDF and return dictionary (backward compatible)
    
    Args:
        pdf_path: Path to the PDF file
        config: Optional AirlineConfig for custom parsing rules
        
    Returns:
        Dictionary containing extracted reservation information
    """
    parser = AirlinePDFParser(config)
    reservation = parser.parse_pdf(pdf_path)
    return reservation.to_dict()


def create_airline_config(airline_name: str) -> AirlineConfig:
    """
    Create a configuration for a specific airline
    
    Args:
        airline_name: Name of the airline
        
    Returns:
        AirlineConfig object configured for the airline
    """
    config = AirlineConfig(airline_name)
    
    # Add airline-specific customizations here
    # Example:
    # if airline_name.lower() == 'qantas':
    #     config.add_pattern('pnr', r'Booking Reference[:\s]*([A-Z0-9]{6})')
    
    return config


def parse_with_debug(pdf_path: str, config: Optional[AirlineConfig] = None) -> Tuple[Dict[str, Any], str, List]:
    """
    Parse PDF and return reservation data along with debug information
    
    Args:
        pdf_path: Path to the PDF file
        config: Optional AirlineConfig for custom parsing rules
        
    Returns:
        Tuple of (reservation_dict, extracted_text, tables)
    """
    parser = AirlinePDFParser(config)
    reservation = parser.parse_pdf(pdf_path)
    return reservation.to_dict(), parser.get_extracted_text(), parser.get_tables()


if __name__ == "__main__":
    # Example usage
    import sys
    
    if len(sys.argv) > 1:
        pdf_file = sys.argv[1]
        try:
            reservation = parse_airline_pdf(pdf_file)
            print("Extracted Information:")
            print("=" * 50)
            
            import json
            print(json.dumps(reservation, indent=2))
            
        except Exception as e:
            print(f"Error: {str(e)}")
    else:
        print("Usage: python airline_parser.py <pdf_file_path>")
