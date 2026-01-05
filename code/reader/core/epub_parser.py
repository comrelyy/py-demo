import os
from ebooklib import epub, ITEM_DOCUMENT, ITEM_IMAGE, ITEM_STYLE
from bs4 import BeautifulSoup
import lxml.html as xhtml


class Chapter:
    """章节模型"""
    def __init__(self, id, book_id, title, position=0, content=""):
        self.id = id
        self.book_id = book_id
        self.title = title
        self.position = position  # 章节在书中的位置（字节或页码）
        self.content = content
    
    def __str__(self):
        return f"{self.title} (Chapter {self.position}) - {self.content}"
    
class EpubParser:
    """EPUB电子书解析器"""
    def __init__(self, file_path):
        """
        初始化EPUB解析器
        :param file_path: EPUB文件路径
        """
        self.file_path = file_path
        self.book = epub.read_epub(self.file_path)
        self.metadata = self._extract_metadata() # 提取元数据
        
        self.chapters = self._extract_chapters() # 提取章节列表
        self.chapter_contents_map = self._extract_chapter_contents() # 提取章节内容映射

    def _extract_metadata(self):
        """
        提取EPUB书中的元数据
        :return: 元数据字典
        """
        metadata = {}
        metadata['title'] = self.book.get_metadata('DC', 'title')[0][0]
        metadata['author'] = self.book.get_metadata('DC', 'creator')[0][0]
        metadata['language'] = self.book.get_metadata('DC', 'language')[0][0]
        print(metadata)
        return metadata
        
    
    def _extract_chapters(self):
        """
        提取EPUB书中的章节列表
        :return: 章节列表（Chapter对象）
        """
        chapters = []
        index = 0
        for item in self.book.get_items():
            if index > 6:
                break
            if item.get_type() == ITEM_DOCUMENT:
                chapter_id = item.get_id()
                chapter_title = item.get_name()
                chapter = Chapter(chapter_id,465667884850238, chapter_title, position=index)
                print(chapter)
                chapters.append(chapter)
                index += 1
        return chapters
    
    def _extract_chapter_contents(self):
        """
        提取EPUB书中每个章节的内容
        :return: 章节内容映射（{章节ID：章节内容}）
        """
        chapter_contents_map = {}
        for chapter in self.chapters:
            chapter_id = chapter.id
            chapter_item = self.book.get_item_with_id(chapter_id)
            chapter_content = chapter_item.get_content().decode('utf-8')
            chapter_contents_map[chapter_id] = chapter_content
            print(chapter_content)
        return chapter_contents_map
    
def main():
        """
        主函数，执行EPUB解析
        """
        new_epub_parser = EpubParser('/Users/cairuir/cairr/python_workspace/py-demo/code/reader/downloads/小灰漫画算法合集（共3册）.epub')

if __name__ == "__main__":
    main()
