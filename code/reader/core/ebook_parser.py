"""
电子书解析器
支持多种电子书格式的解析
"""
import os
from .models import Book, Chapter
from ebooklib import epub, ITEM_DOCUMENT, ITEM_IMAGE, ITEM_STYLE
from bs4 import BeautifulSoup
import lxml.html as xhtml

class EbookParser:
    """电子书解析器"""
    
    def __init__(self):
        self.supported_formats = ['txt', 'pdf', 'epub']
    
    def parse(self, book_path, book_format):
        """
        解析电子书
        :param book_path: 电子书文件路径
        :param book_format: 电子书格式
        :return: 解析后的内容和元数据
        """
        book_format = book_format.lower()
        
        if book_format not in self.supported_formats:
            raise ValueError(f"不支持的电子书格式: {book_format}")
        
        if not os.path.exists(book_path):
            raise FileNotFoundError(f"电子书文件不存在: {book_path}")
        
        # 根据不同的格式调用相应的解析方法
        if book_format == 'txt':
            return self._parse_txt(book_path)
        elif book_format == 'pdf':
            return self._parse_pdf(book_path)
        elif book_format == 'epub':
            return self._parse_epub(book_path)
    
    def _parse_txt(self, file_path):
        """
        解析TXT格式电子书
        :param file_path: 文件路径
        :return: 内容和元数据
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            metadata = {
                'format': 'txt',
                'total_chars': len(content),
                'total_lines': len(content.splitlines())
            }
            
            return content, metadata
        except Exception as e:
            raise Exception(f"解析TXT文件时出错: {str(e)}")
    
    def _parse_pdf(self, file_path):
        """
        解析PDF格式电子书
        :param file_path: 文件路径
        :return: 内容和元数据
        """
        # 在实际应用中，需要安装并使用PyPDF2或pdfplumber等库
        # 示例代码：
        # import PyPDF2
        # with open(file_path, 'rb') as f:
        #     pdf_reader = PyPDF2.PdfReader(f)
        #     content = ""
        #     for page in pdf_reader.pages:
        #         content += page.extract_text()
        
        metadata = {
            'format': 'pdf',
            'total_pages': 100,  # 示例页数
            'total_chars': 50000  # 示例字符数
        }
        
        content = f"这是PDF文件 {os.path.basename(file_path)} 的模拟内容"
        return content, metadata
    
    def _parse_epub(self, file_path):
        """
        解析EPUB格式电子书
        :param file_path: 文件路径
        :return: 内容和元数据
        """
        # 在实际应用中，需要安装并使用epub库
        # 示例代码：
        
        book = epub.read_epub(file_path)
        chapters = []
        index = 0
        for item in book.get_items():
            if index > 6:
                break
            if item.get_type() == ITEM_DOCUMENT:
                print(item)
                chapter_id = item.get_id()
                chapter_title = item.get_name().split("/")[-1].replace(".xhtml", "").replace(".html", "")
               # chapter_position = item.get_position()
                chapter = Chapter(chapter_id, 465667884850238, chapter_title)
                chapters.append(chapter)
                index += 1
                content = item.get_content().decode('utf-8')
               ## tree = xhtml.fromstring(content)
               # content_text  = " ".join([text.strip() for text in tree.xpath("//text()") if text.strip()])
                print(content)
                
        metadata = {
            'format': 'epub',
            'total_chapters': len(chapters),  # 示例章节数
            'total_chars': 80000  # 示例字符数
        }
        
        #content = f"这是EPUB文件 {os.path.basename(file_path)} 的模拟内容"
        return chapters, metadata
    
    def get_total_positions(self, metadata):
        """
        获取电子书的总位置数（用于计算进度百分比）
        :param metadata: 电子书元数据
        :return: 总位置数
        """
        if 'total_chars' in metadata:
            return metadata['total_chars']
        elif 'total_pages' in metadata:
            return metadata['total_pages']
        elif 'total_chapters' in metadata:
            return metadata['total_chapters']
        else:
            return 100  # 默认值