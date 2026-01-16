"""
OCR Handler for extracting text from images and image-based PDFs
Handles all OCR-related functionality separately
"""

from typing import Optional
from PIL import Image
import io

# Try to import OCR library
try:
    import pytesseract
    OCR_AVAILABLE = True
except ImportError:
    OCR_AVAILABLE = False
    pytesseract = None


class OCRHandler:
    """Handles OCR operations for image files and image-based PDFs"""
    
    def __init__(self):
        """Initialize OCR handler"""
        self.ocr_available = OCR_AVAILABLE
    
    def is_available(self) -> bool:
        """Check if OCR is available"""
        return self.ocr_available
    
    def extract_text_from_image(self, image_path: str) -> str:
        """
        Extract text from image file using OCR
        
        Args:
            image_path: Path to image file (PNG, JPG, etc.)
            
        Returns:
            Extracted text from image
            
        Raises:
            ImportError: If pytesseract is not installed
            Exception: If image processing fails
        """
        if not self.ocr_available:
            raise ImportError(
                "pytesseract is not installed. Install it with: pip install pytesseract\\n"
                "Also ensure Tesseract OCR is installed on your system.\\n"
                "Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki\\n"
                "Mac: brew install tesseract\\n"
                "Linux: sudo apt install tesseract-ocr"
            )
        
        try:
            # Open and process image
            img = Image.open(image_path)
            
            # Convert to RGB if necessary
            if img.mode != 'RGB':
                img = img.convert('RGB')
            
            # Extract text using OCR
            text = pytesseract.image_to_string(img)
            return text
        except Exception as e:
            raise Exception(f"Error extracting text from image: {str(e)}")
    
    def extract_text_from_pil_image(self, pil_image: Image.Image) -> str:
        """
        Extract text from PIL Image object using OCR
        
        Args:
            pil_image: PIL Image object
            
        Returns:
            Extracted text from image
            
        Raises:
            ImportError: If pytesseract is not installed
            Exception: If OCR processing fails
        """
        if not self.ocr_available:
            raise ImportError("pytesseract is not installed")
        
        try:
            # Convert to RGB if necessary
            if pil_image.mode != 'RGB':
                pil_image = pil_image.convert('RGB')
            
            # Extract text using OCR
            text = pytesseract.image_to_string(pil_image)
            return text
        except Exception as e:
            raise Exception(f"Error extracting text from PIL image: {str(e)}")
    
    def preprocess_image(self, image: Image.Image, 
                        grayscale: bool = True,
                        contrast: float = 1.5,
                        sharpness: float = 1.5) -> Image.Image:
        """
        Preprocess image for better OCR accuracy
        
        Args:
            image: PIL Image object
            grayscale: Convert to grayscale
            contrast: Contrast enhancement factor (1.0 = no change)
            sharpness: Sharpness enhancement factor (1.0 = no change)
            
        Returns:
            Preprocessed PIL Image
        """
        try:
            from PIL import ImageEnhance
            
            # Convert to grayscale if requested
            if grayscale and image.mode != 'L':
                image = image.convert('L')
            
            # Enhance contrast
            if contrast != 1.0:
                enhancer = ImageEnhance.Contrast(image)
                image = enhancer.enhance(contrast)
            
            # Enhance sharpness
            if sharpness != 1.0:
                enhancer = ImageEnhance.Sharpness(image)
                image = enhancer.enhance(sharpness)
            
            return image
        except Exception as e:
            # Return original image if preprocessing fails
            return image
    
    def extract_with_preprocessing(self, image_path: str,
                                   grayscale: bool = True,
                                   contrast: float = 1.5,
                                   sharpness: float = 1.5) -> str:
        """
        Extract text with image preprocessing for better accuracy
        
        Args:
            image_path: Path to image file
            grayscale: Convert to grayscale
            contrast: Contrast enhancement factor
            sharpness: Sharpness enhancement factor
            
        Returns:
            Extracted text from preprocessed image
        """
        if not self.ocr_available:
            raise ImportError("pytesseract is not installed")
        
        try:
            # Open image
            img = Image.open(image_path)
            
            # Preprocess
            img = self.preprocess_image(img, grayscale, contrast, sharpness)
            
            # Extract text
            text = pytesseract.image_to_string(img)
            return text
        except Exception as e:
            raise Exception(f"Error extracting text with preprocessing: {str(e)}")
    
    def get_ocr_data(self, image_path: str) -> dict:
        """
        Get detailed OCR data including bounding boxes and confidence scores
        
        Args:
            image_path: Path to image file
            
        Returns:
            Dictionary with OCR data including text, boxes, and confidence
        """
        if not self.ocr_available:
            raise ImportError("pytesseract is not installed")
        
        try:
            img = Image.open(image_path)
            
            if img.mode != 'RGB':
                img = img.convert('RGB')
            
            # Get detailed OCR data
            data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)
            return data
        except Exception as e:
            raise Exception(f"Error getting OCR data: {str(e)}")


# Create a global OCR handler instance
ocr_handler = OCRHandler()


# Convenience functions
def extract_text_from_image(image_path: str) -> str:
    """
    Convenience function to extract text from image
    
    Args:
        image_path: Path to image file
        
    Returns:
        Extracted text
    """
    return ocr_handler.extract_text_from_image(image_path)


def is_ocr_available() -> bool:
    """
    Check if OCR is available
    
    Returns:
        True if pytesseract is installed and available
    """
    return ocr_handler.is_available()


def extract_with_preprocessing(image_path: str,
                              grayscale: bool = True,
                              contrast: float = 1.5,
                              sharpness: float = 1.5) -> str:
    """
    Extract text with image preprocessing
    
    Args:
        image_path: Path to image file
        grayscale: Convert to grayscale
        contrast: Contrast enhancement
        sharpness: Sharpness enhancement
        
    Returns:
        Extracted text
    """
    return ocr_handler.extract_with_preprocessing(
        image_path, grayscale, contrast, sharpness
    )
