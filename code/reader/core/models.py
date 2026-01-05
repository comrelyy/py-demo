"""
数据模型定义
"""

class Book:
    """电子书模型"""
    def __init__(self, id, title, file_path, file_format, size,thumb_url="", dlink="", author=""):
        self.id = id
        self.title = title
        self.file_path = file_path
        self.file_format = file_format.lower()
        self.size = size
        self.thumb_url = thumb_url
        self.dlink = dlink
        self.author = author
        self.is_downloaded = False
    
    def __str__(self):
        return f"{self.title} by {self.id} ({self.file_format})"

class Chapter:
    """章节模型"""
    def __init__(self, id, book_id, title, position=0, content=""):
        self.id = id
        self.book_id = book_id
        self.title = title
        self.position = position  # 章节在书中的位置（字节或页码）
        self.content = content
    
    def __str__(self):
        return f"{self.title} (Chapter {self.position})"

class ReadingProgress:
    """阅读进度模型"""
    def __init__(self, book_id, position=0, percentage=0.0, last_read=None):
        self.book_id = book_id
        self.position = position  # 阅读位置（字节或页码）
        self.percentage = percentage  # 阅读百分比
        self.last_read = last_read  # 最后阅读时间
    
    def update_progress(self, position, percentage, last_read):
        """更新阅读进度"""
        self.position = position
        self.percentage = percentage
        self.last_read = last_read