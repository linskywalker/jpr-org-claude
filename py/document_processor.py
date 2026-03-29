"""
J-PHOENIX Document Processor
============================
Extract knowledge from Word and Excel files for the knowledge base.

Dependencies:
    pip install python-docx openpyxl pandas xlrd

Usage:
    from document_processor import DocumentProcessor
    
    processor = DocumentProcessor()
    processor.extract_docx("path/to/file.docx")
    processor.extract_excel("path/to/file.xlsx")
"""

from pathlib import Path
from typing import Dict, List, Optional, Union
import json
from datetime import datetime

try:
    from docx import Document
    from docx.table import Table
    HAS_DOCX = True
except ImportError:
    HAS_DOCX = False
    print("Warning: python-docx not installed. Install with: pip install python-docx")

try:
    import openpyxl
    import pandas as pd
    HAS_EXCEL = True
except ImportError:
    HAS_EXCEL = False
    print("Warning: openpyxl/pandas not installed. Install with: pip install openpyxl pandas")


class DocumentProcessor:
    """Extract and process knowledge from Word and Excel documents."""
    
    def __init__(self, output_dir: Optional[Path] = None):
        """
        Initialize the document processor.
        
        Args:
            output_dir: Directory for output files. Defaults to current directory.
        """
        self.output_dir = Path(output_dir) if output_dir else Path.cwd()
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    # =========================================================================
    # Word Document Processing
    # =========================================================================
    
    def extract_docx(self, file_path: Union[str, Path]) -> Dict:
        """
        Extract content from a Word document.
        
        Args:
            file_path: Path to the .docx file
            
        Returns:
            Dictionary containing extracted content
        """
        if not HAS_DOCX:
            raise ImportError("python-docx is required. Install with: pip install python-docx")
        
        file_path = Path(file_path)
        doc = Document(file_path)
        
        result = {
            "filename": file_path.name,
            "extracted_at": datetime.now().isoformat(),
            "sections": [],
            "tables": [],
            "metadata": {}
        }
        
        # Extract core properties
        if doc.core_properties:
            result["metadata"] = {
                "author": doc.core_properties.author,
                "title": doc.core_properties.title,
                "created": str(doc.core_properties.created) if doc.core_properties.created else None,
                "modified": str(doc.core_properties.modified) if doc.core_properties.modified else None,
            }
        
        # Extract sections by headings
        current_section = {"heading": "Introduction", "level": 0, "content": []}
        
        for para in doc.paragraphs:
            if para.style.name.startswith('Heading'):
                # Save previous section
                if current_section["content"]:
                    result["sections"].append(current_section)
                
                # Start new section
                level = int(para.style.name.replace('Heading ', '')) if 'Heading ' in para.style.name else 1
                current_section = {
                    "heading": para.text,
                    "level": level,
                    "content": []
                }
            else:
                if para.text.strip():
                    current_section["content"].append(para.text)
        
        # Save last section
        if current_section["content"]:
            result["sections"].append(current_section)
        
        # Extract tables
        for i, table in enumerate(doc.tables):
            table_data = self._extract_table(table)
            result["tables"].append({
                "index": i,
                "rows": len(table.rows),
                "cols": len(table.columns),
                "data": table_data
            })
        
        return result
    
    def _extract_table(self, table: 'Table') -> List[List[str]]:
        """Extract data from a Word table."""
        data = []
        for row in table.rows:
            row_data = [cell.text.strip() for cell in row.cells]
            data.append(row_data)
        return data
    
    # =========================================================================
    # Excel Processing
    # =========================================================================
    
    def extract_excel(self, file_path: Union[str, Path], 
                      sheet_names: Optional[List[str]] = None) -> Dict:
        """
        Extract content from an Excel file.
        
        Args:
            file_path: Path to the .xlsx file
            sheet_names: Optional list of sheet names to extract
            
        Returns:
            Dictionary containing extracted content
        """
        if not HAS_EXCEL:
            raise ImportError("openpyxl and pandas required. Install with: pip install openpyxl pandas")
        
        file_path = Path(file_path)
        
        result = {
            "filename": file_path.name,
            "extracted_at": datetime.now().isoformat(),
            "sheets": {}
        }
        
        # Load workbook for metadata
        wb = openpyxl.load_workbook(file_path, read_only=True, data_only=True)
        all_sheets = wb.sheetnames
        wb.close()
        
        # Determine which sheets to process
        sheets_to_process = sheet_names if sheet_names else all_sheets
        
        for sheet_name in sheets_to_process:
            if sheet_name not in all_sheets:
                continue
                
            try:
                df = pd.read_excel(file_path, sheet_name=sheet_name)
                
                result["sheets"][sheet_name] = {
                    "rows": len(df),
                    "columns": list(df.columns),
                    "sample_data": df.head(5).to_dict(orient='records'),
                    "dtypes": {col: str(dtype) for col, dtype in df.dtypes.items()}
                }
            except Exception as e:
                result["sheets"][sheet_name] = {"error": str(e)}
        
        return result
    
    def excel_to_dataframe(self, file_path: Union[str, Path], 
                           sheet_name: str = None) -> 'pd.DataFrame':
        """
        Load an Excel sheet as a pandas DataFrame.
        
        Args:
            file_path: Path to the Excel file
            sheet_name: Sheet name to load (default: first sheet)
            
        Returns:
            pandas DataFrame
        """
        if not HAS_EXCEL:
            raise ImportError("pandas required. Install with: pip install pandas openpyxl")
        
        return pd.read_excel(file_path, sheet_name=sheet_name)
    
    # =========================================================================
    # Knowledge Generation
    # =========================================================================
    
    def generate_knowledge_summary(self, extracted_data: Dict) -> str:
        """
        Generate a markdown summary from extracted document data.
        
        Args:
            extracted_data: Output from extract_docx or extract_excel
            
        Returns:
            Markdown formatted summary
        """
        lines = [
            f"# Knowledge Summary: {extracted_data.get('filename', 'Unknown')}",
            f"",
            f"**Extracted:** {extracted_data.get('extracted_at', 'N/A')}",
            ""
        ]
        
        # Handle Word document
        if "sections" in extracted_data:
            lines.append("## Document Structure")
            lines.append("")
            for section in extracted_data["sections"]:
                indent = "  " * (section.get("level", 1) - 1)
                lines.append(f"{indent}- **{section['heading']}** ({len(section['content'])} paragraphs)")
            
            if extracted_data.get("tables"):
                lines.append("")
                lines.append(f"## Tables: {len(extracted_data['tables'])}")
                for table in extracted_data["tables"]:
                    lines.append(f"- Table {table['index']+1}: {table['rows']}×{table['cols']}")
        
        # Handle Excel file
        if "sheets" in extracted_data:
            lines.append("## Sheets")
            lines.append("")
            for sheet_name, sheet_data in extracted_data["sheets"].items():
                if "error" in sheet_data:
                    lines.append(f"- **{sheet_name}**: Error - {sheet_data['error']}")
                else:
                    lines.append(f"- **{sheet_name}**: {sheet_data['rows']} rows, {len(sheet_data['columns'])} columns")
        
        return "\n".join(lines)
    
    def save_to_json(self, data: Dict, output_name: str) -> Path:
        """Save extracted data to JSON file."""
        output_path = self.output_dir / f"{output_name}.json"
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return output_path
    
    def save_to_markdown(self, data: Dict, output_name: str) -> Path:
        """Save knowledge summary to markdown file."""
        output_path = self.output_dir / f"{output_name}.md"
        summary = self.generate_knowledge_summary(data)
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(summary)
        return output_path


# =============================================================================
# CLI Interface
# =============================================================================

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python document_processor.py <file_path> [output_dir]")
        print("")
        print("Examples:")
        print("  python document_processor.py report.docx")
        print("  python document_processor.py data.xlsx ./output")
        sys.exit(1)
    
    file_path = Path(sys.argv[1])
    output_dir = Path(sys.argv[2]) if len(sys.argv) > 2 else Path.cwd()
    
    processor = DocumentProcessor(output_dir)
    
    if file_path.suffix.lower() == '.docx':
        data = processor.extract_docx(file_path)
    elif file_path.suffix.lower() in ['.xlsx', '.xls']:
        data = processor.extract_excel(file_path)
    else:
        print(f"Unsupported file type: {file_path.suffix}")
        sys.exit(1)
    
    # Save outputs
    json_path = processor.save_to_json(data, file_path.stem)
    md_path = processor.save_to_markdown(data, file_path.stem)
    
    print(f"Extracted: {file_path.name}")
    print(f"  JSON: {json_path}")
    print(f"  Markdown: {md_path}")
