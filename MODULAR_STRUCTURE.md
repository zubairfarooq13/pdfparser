# Modular Structure Documentation

## Overview

The airline parser has been refactored into a clean, modular architecture for better maintainability, extensibility, and separation of concerns.

## Module Organization

### 1. **constants.py** - Static Data & Patterns
**Purpose**: Central repository for all static data, patterns, and configuration constants

**Contents**:
- `EXTRACTION_PATTERNS`: 150+ regex patterns organized by field type
  - pnr, name, flight_number, seat, airport_code, date, time, email, phone, ticket_number, amount, class, group_name, airline_name, baggage
- `FIELD_ALIASES`: 60+ alternative field names for fuzzy matching
- `AIRLINE_CODES`: 50+ airline code-to-name mappings (AA → American Airlines, etc.)
- `KNOWN_AIRPORTS`: 100+ airport codes worldwide (JFK, LHR, SYD, etc.)
- `EXCLUDED_WORDS`: Common words to filter out when extracting airport codes
- `ITINERARY_PATTERNS`: Regex patterns for different itinerary layouts
- `IMAGE_EXTENSIONS`: Supported image file formats for OCR

**Why Separate**: 
- Easy to add new patterns without touching parser logic
- Single source of truth for all static data
- No code duplication
- Easy to maintain and extend

### 2. **models.py** - Data Models
**Purpose**: Define data structures and configuration classes

**Contents**:
- `AirlineConfig`: Configuration class for airline-specific parsing
  - Methods: `add_pattern()`, `add_alias()`
  - Properties: `name`, `custom_patterns`, `custom_aliases`
  
- `AirlineReservation`: Data model for reservation information
  - All reservation fields (passenger, flight details, payment, etc.)
  - Methods: `to_dict()`, `__str__()`

**Why Separate**:
- Clean data model definitions
- Type safety with dataclass-like structure
- Reusable across different modules
- Easy to extend with new fields

### 3. **ocr_handler.py** - OCR Functionality
**Purpose**: Handle text extraction from images and screenshots

**Contents**:
- `OCRHandler` class with methods:
  - `extract_text_from_image(image_path)`: Extract from file path
  - `extract_text_from_pil_image(pil_image)`: Extract from PIL Image
  - `preprocess_image(img)`: Image preprocessing for better OCR
  - `extract_with_preprocessing(image_path)`: Enhanced OCR with preprocessing
  - `get_ocr_data(image_path)`: Get detailed OCR data with positions

**Features**:
- Graceful fallback if pytesseract not installed
- Support for both file paths and PIL Image objects
- Image preprocessing for better accuracy
- Clear error messages with installation instructions

**Why Separate**:
- OCR is completely independent of PDF parsing
- Can be used standalone for other projects
- Optional dependency (works without Tesseract)
- Easy to swap OCR engines

### 4. **airline_parser.py** - Main Parser Logic
**Purpose**: Core parsing engine with extraction strategies

**Contents**:
- `AirlinePDFParser` class with:
  - 4 extraction strategies (custom patterns, standard patterns, fuzzy matching, tables)
  - PDF text and table extraction
  - Image/screenshot support via OCR
  - Smart field extraction with fallbacks
  - Batch processing capabilities

**Key Methods**:
- `parse_file(file_path)`: Parse PDF or image file
- `parse_pdf(pdf_path)`: Parse PDF (backward compatible)
- `smart_extract()`: Intelligent extraction with multiple strategies
- `extract_text_from_pdf()`: Extract text and tables from PDF
- `find_field_with_alias()`: Fuzzy matching with aliases
- `extract_from_tables()`: Table-based extraction

**Why Keep Together**:
- Core business logic should stay cohesive
- Methods work together for extraction strategies
- Easier to understand the complete parsing flow

### 5. **airline_configs.py** - Pre-built Configurations
**Purpose**: Ready-to-use configurations for specific airlines

**Contents**:
- `get_qantas_config()`: Qantas-specific patterns
- `get_emirates_config()`: Emirates-specific patterns
- `get_united_config()`: United Airlines patterns
- `get_indigo_config()`: IndiGo patterns
- More airline-specific configs...

**Why Separate**:
- Users can easily add airline-specific configs
- Doesn't clutter main parser
- Optional - use only if needed
- Examples for creating custom configs

## Import Structure

```python
# Main parser imports from all modules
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
from ocr_handler import OCRHandler

# Airline configs import from models
from models import AirlineConfig

# Example usage imports what it needs
from airline_parser import AirlinePDFParser, parse_airline_file
from airline_configs import get_qantas_config
```

## Benefits of Modular Structure

### 1. **Maintainability**
- Each module has a single, clear responsibility
- Easy to locate and fix bugs
- Changes don't affect unrelated code

### 2. **Extensibility**
- Add new patterns in constants.py
- Add new airlines in airline_configs.py
- Extend OCR in ocr_handler.py
- Parser logic stays clean

### 3. **Testability**
- Each module can be tested independently
- Mock dependencies easily
- Unit tests for each module

### 4. **Reusability**
- OCR handler can be used in other projects
- Models can be imported by other tools
- Constants can be shared across applications

### 5. **Readability**
- Clear structure from file names
- No 700+ line monolithic files
- Easy for new developers to understand

### 6. **Collaboration**
- Multiple developers can work on different modules
- Less merge conflicts
- Clear ownership of each component

## Migration Guide

### Before (Monolithic)
```python
from airline_parser import AirlinePDFParser

parser = AirlinePDFParser()
# All patterns, codes, OCR logic in one file
```

### After (Modular)
```python
from airline_parser import AirlinePDFParser
from models import AirlineConfig
from airline_configs import get_qantas_config

# Same usage - backward compatible!
parser = AirlinePDFParser()

# Or use airline-specific config
config = get_qantas_config()
parser = AirlinePDFParser(config)
```

**No breaking changes!** The public API remains the same.

## File Sizes (Before → After)

- airline_parser.py: 708 lines → 419 lines (-41%)
- constants.py: 0 → 266 lines (NEW)
- models.py: 0 → 82 lines (NEW)
- ocr_handler.py: 0 → 115 lines (NEW)
- airline_configs.py: 134 lines (updated imports)

**Total**: More organized, easier to navigate!

## Best Practices

### Adding New Patterns
1. Add to `EXTRACTION_PATTERNS` in constants.py
2. Add aliases to `FIELD_ALIASES` if needed
3. Use in parser with `EXTRACTION_PATTERNS['field_name']`

### Creating Airline Config
1. Create function in airline_configs.py
2. Import `AirlineConfig` from models
3. Add patterns and aliases
4. Return config object

### Extending OCR
1. Add methods to `OCRHandler` class in ocr_handler.py
2. Keep OCR logic separate from parsing
3. Handle errors gracefully

### Modifying Parser Logic
1. Update methods in `AirlinePDFParser` class
2. Import what you need from other modules
3. Don't hardcode patterns - use constants

## Future Enhancements

Possible additions to the modular structure:

1. **validators.py**: Field validation logic (email, phone, dates)
2. **exporters.py**: Different export formats (JSON, CSV, XML)
3. **preprocessors.py**: PDF preprocessing utilities
4. **utils.py**: Helper functions for text cleaning
5. **tests/**: Comprehensive test suite for each module

## Conclusion

The modular architecture makes the airline parser:
- **Easier to maintain**: Clear separation of concerns
- **Easier to extend**: Add features without breaking existing code
- **Easier to test**: Independent modules
- **Easier to understand**: Logical organization
- **More professional**: Industry-standard architecture

All while maintaining **100% backward compatibility** with existing code!
