from abc import ABC, abstractmethod
from typing import BinaryIO
import PyPDF2

class DocumentHandler(ABC):
    """Base class for document handlers."""
    
    @abstractmethod
    def extract_text(self, file_obj: BinaryIO) -> str:
        """Extract text from the document."""
        pass

    @abstractmethod
    def get_metadata(self, file_obj: BinaryIO) -> dict:
        """Extract metadata from the document."""
        pass

class PDFHandler(DocumentHandler):
    """Handler for PDF documents."""
    
    def extract_text(self, file_obj: BinaryIO) -> str:
        """Extract text from a PDF document."""
        try:
            reader = PyPDF2.PdfReader(file_obj)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text
        except Exception as e:
            raise RuntimeError(f"Failed to extract text from PDF: {str(e)}")
    
    def get_metadata(self, file_obj: BinaryIO) -> dict:
        """Extract metadata from a PDF document."""
        try:
            reader = PyPDF2.PdfReader(file_obj)
            metadata = reader.metadata
            if metadata is None:
                metadata = {}
            return dict(metadata)
        except Exception as e:
            raise RuntimeError(f"Failed to extract metadata from PDF: {str(e)}")

class TXTHandler(DocumentHandler):
    """Handler for text documents."""
    
    def extract_text(self, file_obj: BinaryIO) -> str:
        """Extract text from a text file."""
        try:
            content = file_obj.read()
            if isinstance(content, bytes):
                return content.decode("utf-8")
            return content
        except UnicodeDecodeError:
            # Try different encodings if UTF-8 fails
            try:
                content = file_obj.read()
                return content.decode("latin-1")
            except Exception as e:
                raise RuntimeError(f"Failed to decode text file: {str(e)}")
        except Exception as e:
            raise RuntimeError(f"Failed to read text file: {str(e)}")
    
    def get_metadata(self, file_obj: BinaryIO) -> dict:
        """Extract metadata from a text file."""
        try:
            import os
            stat = os.fstat(file_obj.fileno())
            return {
                "size": stat.st_size,
                "created": stat.st_ctime,
                "modified": stat.st_mtime,
                "accessed": stat.st_atime
            }
        except Exception as e:
            raise RuntimeError(f"Failed to extract metadata from text file: {str(e)}")
