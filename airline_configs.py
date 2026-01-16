"""
Airline-specific configurations for flexible PDF parsing
Each airline can have custom patterns and field mappings
"""

from models import AirlineConfig


def get_qantas_config() -> AirlineConfig:
    """Configuration for Qantas Airways PDFs"""
    config = AirlineConfig("Qantas")
    
    # Custom patterns specific to Qantas format
    config.add_pattern('pnr', r'Booking\s*reference[:\s]*([A-Z0-9]{6})')
    config.add_pattern('name', r'Passenger[:\s]*([A-Z][a-zA-Z\s\.]+?)(?:\(|$|\n)')
    
    # Field aliases
    config.add_alias('departure_airport', 'Depart')
    config.add_alias('arrival_airport', 'Arrive')
    
    return config


def get_emirates_config() -> AirlineConfig:
    """Configuration for Emirates Airlines PDFs"""
    config = AirlineConfig("Emirates")
    
    config.add_pattern('pnr', r'Booking\s*Code[:\s]*([A-Z0-9]{6})')
    config.add_pattern('ticket_number', r'Ticket\s*Number[:\s]*(\d{13})')
    
    return config


def get_united_config() -> AirlineConfig:
    """Configuration for United Airlines PDFs"""
    config = AirlineConfig("United Airlines")
    
    config.add_pattern('pnr', r'Confirmation\s*number[:\s]*([A-Z0-9]{6})')
    config.add_pattern('pnr', r'Record\s*locator[:\s]*([A-Z0-9]{6})')
    
    return config


def get_delta_config() -> AirlineConfig:
    """Configuration for Delta Air Lines PDFs"""
    config = AirlineConfig("Delta Air Lines")
    
    config.add_pattern('pnr', r'Confirmation[:\s]*([A-Z0-9]{6})')
    
    return config


def get_indigo_config() -> AirlineConfig:
    """Configuration for IndiGo Airlines PDFs"""
    config = AirlineConfig("IndiGo")
    
    config.add_pattern('pnr', r'PNR[:\s]*([A-Z0-9]{6})')
    config.add_pattern('pnr', r'Booking\s*ID[:\s]*([A-Z0-9]{6})')
    
    return config


def get_air_india_config() -> AirlineConfig:
    """Configuration for Air India PDFs"""
    config = AirlineConfig("Air India")
    
    config.add_pattern('pnr', r'PNR[:\s]*([A-Z0-9]{6})')
    
    return config


def get_british_airways_config() -> AirlineConfig:
    """Configuration for British Airways PDFs"""
    config = AirlineConfig("British Airways")
    
    config.add_pattern('pnr', r'Booking\s*reference[:\s]*([A-Z0-9]{6})')
    
    return config


def get_config_for_airline(airline_name: str) -> AirlineConfig:
    """
    Get configuration for a specific airline
    
    Args:
        airline_name: Name of the airline (case insensitive)
        
    Returns:
        AirlineConfig object for the airline, or generic config if not found
    """
    airline_lower = airline_name.lower()
    
    configs = {
        'qantas': get_qantas_config,
        'emirates': get_emirates_config,
        'united': get_united_config,
        'united airlines': get_united_config,
        'delta': get_delta_config,
        'delta air lines': get_delta_config,
        'indigo': get_indigo_config,
        '6e': get_indigo_config,
        'air india': get_air_india_config,
        'british airways': get_british_airways_config,
    }
    
    config_func = configs.get(airline_lower)
    if config_func:
        return config_func()
    
    # Return generic config
    return AirlineConfig(airline_name)


# Example of how to add a completely custom airline configuration
def create_custom_config(airline_name: str) -> AirlineConfig:
    """
    Template for creating a custom airline configuration
    
    Usage:
        config = create_custom_config("MyAirline")
        config.add_pattern('pnr', r'Your custom pattern here')
        parser = AirlinePDFParser(config)
        reservation = parser.parse_pdf('myairline_booking.pdf')
    """
    config = AirlineConfig(airline_name)
    
    # Add custom patterns
    # config.add_pattern('field_name', r'regex_pattern')
    
    # Add field aliases
    # config.add_alias('field_name', 'alternative_name')
    
    return config
