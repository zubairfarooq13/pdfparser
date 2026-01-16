# 📸 OCR Support - Parse Screenshots & Image-Based PDFs

## 🎉 NEW FEATURE: Screenshot Support!

The airline parser now supports **screenshots** and **image-based PDFs** using OCR (Optical Character Recognition)!

---

## 🚀 Quick Start

### Parse a Screenshot
```python
from airline_parser import parse_airline_file

# Works with PNG, JPG, JPEG, etc.
data = parse_airline_file("booking_screenshot.png")
print(data['passenger_name'])
print(data['pnr_number'])
```

### Parse Mix of PDFs and Screenshots
```python
from airline_parser import AirlinePDFParser

files = [
    "booking1.pdf",
    "booking_screenshot.png",
    "confirmation.jpg",
    "ticket.pdf"
]

parser = AirlinePDFParser()
for file_path in files:
    reservation = parser.parse_file(file_path)
    print(f"{reservation.passenger_name} - {reservation.pnr_number}")
```

---

## 📦 Installation

### Step 1: Install Python Package
```bash
pip install pytesseract
```

### Step 2: Install Tesseract OCR Engine

#### Windows
1. Download installer from: https://github.com/UB-Mannheim/tesseract/wiki
2. Run the installer (typically installs to `C:\Program Files\Tesseract-OCR`)
3. Add to PATH or set in Python:
```python
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
```

#### Mac
```bash
brew install tesseract
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install tesseract-ocr
```

#### Linux (Fedora)
```bash
sudo dnf install tesseract
```

### Step 3: Verify Installation
```bash
tesseract --version
```

Should output something like: `tesseract 5.x.x`

---

## 🎯 Supported File Types

### Image Files (OCR Applied)
- ✅ PNG (`.png`)
- ✅ JPEG/JPG (`.jpg`, `.jpeg`)
- ✅ GIF (`.gif`)
- ✅ BMP (`.bmp`)
- ✅ TIFF (`.tiff`)
- ✅ WebP (`.webp`)

### PDF Files
- ✅ Text-based PDFs (direct extraction)
- ✅ Image-based PDFs (OCR applied automatically)
- ✅ Mixed PDFs (text + images)

---

## 💡 Usage Examples

### Example 1: Parse Screenshot
```python
from airline_parser import parse_airline_file

# Screenshot from phone or computer
data = parse_airline_file("my_booking_screenshot.png")

print(f"PNR: {data['pnr_number']}")
print(f"Flight: {data['flight_details']['flight_number']}")
print(f"Passenger: {data['passenger_name']}")
```

### Example 2: Parse Image-Based PDF
```python
from airline_parser import AirlinePDFParser

# PDF that contains scanned images
parser = AirlinePDFParser()
reservation = parser.parse_file("scanned_ticket.pdf")

print(reservation.passenger_name)
print(reservation.departure_airport)
```

### Example 3: Batch Process Mixed Files
```python
from airline_parser import AirlinePDFParser
from pathlib import Path

parser = AirlinePDFParser()

# Process all PDFs and images in a folder
files = list(Path("bookings").glob("*.*"))

for file in files:
    if file.suffix.lower() in ['.pdf', '.png', '.jpg', '.jpeg']:
        try:
            reservation = parser.parse_file(str(file))
            print(f"✓ {file.name}: {reservation.pnr_number}")
        except Exception as e:
            print(f"✗ {file.name}: {str(e)}")
```

### Example 4: Parse with Airline Config
```python
from airline_parser import AirlinePDFParser
from airline_configs import get_config_for_airline

config = get_config_for_airline("Qantas")
parser = AirlinePDFParser(config)

# Works with both PDFs and screenshots
reservation = parser.parse_file("qantas_screenshot.png")
```

---

## 🔧 Advanced Configuration

### Set Custom Tesseract Path (Windows)
If Tesseract is not in PATH:

```python
import pytesseract

# Set custom path before parsing
pytesseract.pytesseract.tesseract_cmd = r'D:\Tesseract\tesseract.exe'

# Now parse
from airline_parser import parse_airline_file
data = parse_airline_file("screenshot.png")
```

### Improve OCR Accuracy

#### 1. Use High-Resolution Images
- 300 DPI or higher recommended
- Avoid heavily compressed JPEGs

#### 2. Preprocessing (Optional)
```python
from PIL import Image, ImageEnhance
import pytesseract

# Open image
img = Image.open("screenshot.png")

# Convert to grayscale
img = img.convert('L')

# Enhance contrast
enhancer = ImageEnhance.Contrast(img)
img = enhancer.enhance(2)

# Increase sharpness
enhancer = ImageEnhance.Sharpness(img)
img = enhancer.enhance(2)

# Now OCR
text = pytesseract.image_to_string(img)
```

#### 3. Specify Language (if needed)
```python
# For non-English text
text = pytesseract.image_to_string(img, lang='fra')  # French
text = pytesseract.image_to_string(img, lang='deu')  # German
text = pytesseract.image_to_string(img, lang='spa')  # Spanish
```

---

## 🐛 Troubleshooting

### Error: "pytesseract is not installed"
```bash
pip install pytesseract
```

### Error: "TesseractNotFoundError"
**Cause:** Tesseract OCR engine not installed or not in PATH

**Solutions:**
1. Install Tesseract (see installation steps above)
2. Add to PATH
3. Or set path in code:
```python
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
```

### Error: "Permission denied"
**Cause:** File is locked or inaccessible

**Solution:** Check file permissions, close other programs using the file

### Poor OCR Quality
**Causes & Solutions:**
- ❌ Low resolution → ✅ Use higher resolution images (300 DPI+)
- ❌ Blurry image → ✅ Capture clearer screenshot
- ❌ Poor contrast → ✅ Adjust image contrast/brightness
- ❌ Colored background → ✅ Convert to grayscale
- ❌ Handwriting → ✅ OCR works best with printed text

---

## 📊 OCR vs Direct Text Extraction

| Method | When Used | Speed | Accuracy |
|--------|-----------|-------|----------|
| **Direct Text** | Text-based PDFs | Fast ⚡ | Very High 99%+ |
| **OCR** | Screenshots, scanned PDFs | Slower 🐢 | Good 85-95%* |

*OCR accuracy depends on image quality

---

## 💡 Best Practices

### For Best OCR Results:
1. ✅ Use high-resolution screenshots (300 DPI+)
2. ✅ Ensure good contrast (dark text on light background)
3. ✅ Avoid blurry or distorted images
4. ✅ Crop to relevant area only
5. ✅ Use PNG format (lossless) over JPG when possible

### When to Use Screenshots:
- 📱 Booking confirmations from mobile apps
- 🖥️ Web bookings that can't be saved as PDF
- 📧 Email confirmations (screenshot the email)
- 📄 Physical documents (photo with phone)
- 🔒 Protected PDFs that can't be text-extracted

---

## 🎨 Example Workflow

### Mobile App Booking → Parser
```
1. Take screenshot on phone 📱
2. Transfer to computer 💻
3. Run parser:
   data = parse_airline_file("booking_screenshot.png")
4. Get structured data 📊
```

### Email Confirmation → Parser
```
1. Open email with booking 📧
2. Take screenshot 📸
3. Save as PNG
4. Parse:
   data = parse_airline_file("email_screenshot.png")
```

---

## 🔍 How It Works

```
Screenshot/Image File
        ↓
   [OCR Engine]
   (Tesseract)
        ↓
   Extracted Text
        ↓
[Flexible Parser]
(4 strategies)
        ↓
  Structured Data
```

For PDFs:
```
PDF File
   ↓
Text-based? → Yes → Direct Extraction (Fast) ⚡
   ↓ No
Image-based → OCR Applied (Slower) 🐢
   ↓
Extracted Text
   ↓
[Flexible Parser]
   ↓
Structured Data
```

---

## 📝 API Reference

### New Functions

#### `parse_airline_file(file_path, config=None)`
Parse PDF or image file (screenshot)

**Parameters:**
- `file_path` (str): Path to PDF or image file
- `config` (AirlineConfig, optional): Custom configuration

**Returns:** `Dict[str, Any]` - Extracted reservation data

**Example:**
```python
data = parse_airline_file("booking.png")
```

### New Methods

#### `AirlinePDFParser.parse_file(file_path)`
Parse PDF or image file

**Example:**
```python
parser = AirlinePDFParser()
reservation = parser.parse_file("screenshot.jpg")
```

#### `AirlinePDFParser.extract_text_from_image(image_path)`
Extract text from image using OCR

**Example:**
```python
parser = AirlinePDFParser()
text = parser.extract_text_from_image("booking.png")
```

---

## 🆚 Backward Compatibility

All existing code continues to work:
```python
# Old code - still works
from airline_parser import parse_airline_pdf
data = parse_airline_pdf("booking.pdf")

# New code - also works
from airline_parser import parse_airline_file
data = parse_airline_file("booking.pdf")  # PDF
data = parse_airline_file("booking.png")  # Screenshot!
```

---

## 🎉 Summary

✅ **Screenshots supported** - PNG, JPG, etc.  
✅ **Image-based PDFs** - Automatic OCR  
✅ **Mixed files** - Batch process PDFs + images  
✅ **Easy setup** - pip install + Tesseract  
✅ **Same API** - Works like PDF parsing  
✅ **Backward compatible** - Old code still works  

**Now you can parse ANY booking format - PDFs, screenshots, scanned documents!** 📸✈️

---

## 📞 Need Help?

- **Installation issues**: Check Tesseract installation
- **Poor accuracy**: Try preprocessing or higher resolution
- **Not detecting text**: Verify image quality and contrast
- **Error messages**: Check troubleshooting section above

---

**Happy parsing from screenshots! 📸✈️🎉**
