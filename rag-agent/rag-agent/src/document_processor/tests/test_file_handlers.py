import io
import pytest
from unittest.mock import MagicMock, patch
from ..file_handlers import PDFHandler, TXTHandler

class TestPDFHandler:
    def test_extract_text(self):
        handler = PDFHandler()
        mock_pdf = MagicMock()
        mock_page = MagicMock()
        mock_page.extract_text.return_value = "Test content"
        
        with patch("PyPDF2.PdfReader") as mock_reader:
            mock_reader.return_value.pages = [mock_page]
            result = handler.extract_text(mock_pdf)
            
        assert "Test content" in result
        mock_page.extract_text.assert_called_once()

    def test_get_metadata(self):
        handler = PDFHandler()
        mock_pdf = MagicMock()
        test_metadata = {"Author": "Test Author", "Title": "Test Doc"}
        
        with patch("PyPDF2.PdfReader") as mock_reader:
            mock_reader.return_value.metadata = test_metadata
            result = handler.get_metadata(mock_pdf)
            
        assert result == test_metadata

class TestTXTHandler:
    def test_extract_text_utf8(self):
        handler = TXTHandler()
        test_content = "Hello, World!"
        file_obj = io.BytesIO(test_content.encode("utf-8"))
        
        result = handler.extract_text(file_obj)
        assert result == test_content

    def test_extract_text_latin1(self):
        handler = TXTHandler()
        test_content = "Hello, World! ÆØÅ"
        file_obj = io.BytesIO(test_content.encode("latin-1"))
        
        result = handler.extract_text(file_obj)
        assert result == test_content

    def test_get_metadata(self):
        handler = TXTHandler()
        mock_file = MagicMock()
        mock_stat = MagicMock()
        mock_stat.st_size = 1024
        mock_stat.st_ctime = 1000.0
        mock_stat.st_mtime = 1001.0
        mock_stat.st_atime = 1002.0
        
        with patch("os.fstat", return_value=mock_stat):
            result = handler.get_metadata(mock_file)
            
        assert result["size"] == 1024
        assert result["created"] == 1000.0
        assert result["modified"] == 1001.0
        assert result["accessed"] == 1002.0
