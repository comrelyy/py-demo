"""
电子书阅读器主程序
"""
import os
from core.baidu_cloud_client import BaiduCloudClient
from core.ebook_parser import EbookParser
from core.progress_tracker import ProgressTracker
from core.models import Book
from core.utils import format_file_size
import requests
import json

class EbookReaderApp:
    """电子书阅读器主应用"""
    
    def __init__(self, baidu_access_token=None):
        """
        初始化电子书阅读器应用
        :param baidu_access_token: 百度云盘访问令牌
        """
        self.baidu_client = BaiduCloudClient(access_token=baidu_access_token)
        self.parser = EbookParser()
        self.progress_tracker = ProgressTracker()
        self.downloaded_books = {465667884850238: "./downloads/小灰漫画算法合集（共3册）.epub",123456789012345: "/ebooks/其他电子书.pdf"}  # 存储已下载书籍的本地路径
    
    def list_books_from_cloud(self, directory_path="/ebooks"):
        """
        从百度云盘列出电子书
        :param directory_path: 云盘目录路径
        :return: Book对象列表
        """
        print(f"正在从百度云盘目录 '{directory_path}' 获取电子书列表...")
        books = self.baidu_client.list_books_in_directory(directory_path)
        
        if not books:
            print("未找到任何电子书。")
            return []
        
        print(f"找到 {len(books)} 本电子书:")
        for i, book in enumerate(books, 1):
            size_str = format_file_size(book.size)
            print(f"{i}. {book.title} - {book.author} ({book.file_format}, {size_str})")
        
        return books
    
    def download_book(self, book, local_path="./downloads"):
        """
        下载电子书到本地
        :param book: Book对象
        :param local_path: 本地保存路径
        :return: 本地文件路径
        """
        print(f"正在下载电子书: {book.title}")
        local_file_path = self.baidu_client.download_book(book, local_path)
        self.downloaded_books[book.id] = local_file_path
        return local_file_path
    
    def read_book(self, book, position=0):
        """
        阅读电子书
        :param book: Book对象
        :param position: 开始阅读位置
        """
        # 检查是否已下载书籍
        if book.id not in self.downloaded_books:
            print(f"书籍 '{book.title}' 尚未下载，请先下载。")
            return
        
        local_path = self.downloaded_books[book.id]
        print(f"正在解析电子书: {book.title}")
        
        try:
            # 解析电子书
            chapters, metadata = self.parser.parse(local_path, book.file_format)
            print(f"成功解析电子书，格式: {metadata['format']}")
            
            # 获取总位置数
            total_positions = self.parser.get_total_positions(metadata)
            
            # 获取当前阅读进度
            progress = self.progress_tracker.get_progress(book.id)
            
            if position == 0 and progress.position > 0:
                print(f"检测到上次阅读进度: {progress.percentage}%")
                continue_reading = input("是否从上次位置继续阅读？(y/n): ")
                if continue_reading.lower() == 'y':
                    position = progress.position
            
            print(f"\n=== 开始阅读《{book.title}》===")
            print(f"作者: {book.author}")
            print(f"当前位置: {position}/{total_positions} ({(position/total_positions)*100:.1f}%)")
            
            # 模拟阅读过程
            print("\n[模拟阅读内容]")
            for chapter in chapters:
                print(f"\n=== 章节 {chapter.position}：{chapter.title} ===")
                print(chapter.content[:500] + ("..." if len(chapter.content) > 500 else ""))
            
            # 模拟用户阅读并更新进度
            new_position = min(position + 1000, total_positions)  # 模拟阅读了1000个单位
            self.progress_tracker.update_progress(book.id, new_position, total_positions)
            
            print(f"\n阅读结束。当前位置: {new_position}/{total_positions} ({(new_position/total_positions)*100:.1f}%)")
            
        except Exception as e:
            print(f"阅读电子书时出错: {e}")
    
    def show_reading_progress(self):
        """显示所有书籍的阅读进度"""
        print("\n=== 阅读进度 ===")
        progress_data = self.progress_tracker.list_all_progress()
        
        if not progress_data:
            print("暂无阅读进度记录。")
            return
        
        for book_id, progress_info in progress_data.items():
            percentage = progress_info.get('percentage', 0)
            last_read = progress_info.get('last_read', '未知')
            print(f"书籍ID {book_id}: {percentage}% (最后阅读: {last_read})")

def main():
    """主函数"""
    print("=== 电子书阅读器 ===")

    # access_code = "24c9b20b48e25fdc10fe2d05b20c1443"

    # appid = "1211911890"
    # appKey = "K16yRiT50ERBKk48QfCvnqGBTFINftYV"
    # secretKey = "yvgZgQmo81geJ7XEW3UQNduip61ISjet"
    # signKey = "+1Y#1V2RfVs7AhrtjtZzQw0UFtYXyk*7"
    # redirect_uri = "oob"
    # url = "https://openapi.baidu.com/oauth/2.0/token?grant_type=authorization_code&code={}&client_id={}&client_secret={}&redirect_uri={}&scope=basic,netdisk".format(access_code, appKey, secretKey, redirect_uri)
    
    # payload = {}
    # headers = {
    #         "User-Agent": "pan.baidu.com"
    #     }
    # response = requests.request("GET", url, headers=headers, data=payload)
    # print(response.text.encode('utf8').decode('utf8'))
    # json_data = json.loads(response.text)
    # access_token = json_data.get("access_token")
    # print("access_token: ", access_token)
    # 在实际应用中，您需要提供真实的百度云盘访问令牌
    access_token = "121.97f8fe2ad37c0bb445e465f2f24ce5c3.Y5kQ0lLrWlVlU6Pp0TAj7pdDTYlnO-mqkdYKNuQ.Nk5hRQ"
    
    # 创建应用实例
    app = EbookReaderApp(baidu_access_token=access_token)
    
    # 从百度云盘获取电子书列表
#    books = app.list_books_from_cloud("/ebooks")
    
#    if not books:
#        print("没有可阅读的电子书。")
#        return
    
    # 下载第一本书籍进行演示
#    selected_book = books[0]
#    print(f"\n选择下载书籍: {selected_book.title}")
    
    # 下载书籍
#    local_path = app.download_book(selected_book)
    selected_book = Book(
                id=465667884850238,
                title="小灰漫画算法合集（共3册）.epub",
                file_path="/ebooks/小灰漫画算法合集（共3册）.epub",
                file_format="epub",
                size=184596045 / 1000 / 1024,# 转换为MB
            )
    # 阅读书籍
    app.read_book(selected_book)
    
    # 显示阅读进度
    app.show_reading_progress()
    
    print("\n应用运行完毕。")

if __name__ == "__main__":
    main()