"""
阅读进度跟踪器
"""
import json
import os
from datetime import datetime
from .models import ReadingProgress

class ProgressTracker:
    """阅读进度跟踪器"""
    
    def __init__(self, progress_file="./reading_progress.json"):
        """
        初始化进度跟踪器
        :param progress_file: 进度存储文件路径
        """
        self.progress_file = progress_file
        self.progress_data = self._load_progress()
    
    def _load_progress(self):
        """
        从文件加载阅读进度
        :return: 进度数据字典
        """
        if os.path.exists(self.progress_file):
            try:
                with open(self.progress_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except Exception as e:
                print(f"加载进度文件时出错: {e}")
                return {}
        return {}
    
    def _save_progress(self):
        """
        保存阅读进度到文件
        """
        try:
            with open(self.progress_file, 'w', encoding='utf-8') as f:
                json.dump(self.progress_data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"保存进度文件时出错: {e}")
    
    def get_progress(self, book_id):
        """
        获取指定书籍的阅读进度
        :param book_id: 书籍ID
        :return: ReadingProgress对象
        """
        if book_id in self.progress_data:
            progress_info = self.progress_data[book_id]
            return ReadingProgress(
                book_id=book_id,
                position=progress_info.get('position', 0),
                percentage=progress_info.get('percentage', 0.0),
                last_read=progress_info.get('last_read')
            )
        else:
            return ReadingProgress(book_id=book_id)
    
    def update_progress(self, book_id, position, total_positions):
        """
        更新阅读进度
        :param book_id: 书籍ID
        :param position: 当前位置
        :param total_positions: 总位置数
        """
        percentage = (position / total_positions) * 100 if total_positions > 0 else 0
        
        progress_info = {
            'position': position,
            'percentage': round(percentage, 2),
            'last_read': datetime.now().isoformat()
        }
        
        self.progress_data[book_id] = progress_info
        self._save_progress()
        
        print(f"已更新书籍 {book_id} 的阅读进度: {round(percentage, 2)}%")
    
    def list_all_progress(self):
        """
        列出所有书籍的阅读进度
        :return: 进度信息字典
        """
        return self.progress_data