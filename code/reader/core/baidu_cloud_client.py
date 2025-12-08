"""
百度云盘客户端
"""

import os
import json
from datetime import datetime
from .models import Book
import requests

class BaiduCloudClient:
    """百度云盘客户端模拟实现"""
    
    
    
    def __init__(self, access_token=None):
        """
        初始化百度云盘客户端
        :param access_token: 百度云盘访问令牌
        """
        self.access_token = access_token
        # 在实际应用中，这里会初始化真实的百度云盘SDK
        
    def list_books_in_directory(self, directory_path="/ebooks"):
        """
        列出指定目录下的所有电子书
        :param directory_path: 百度云盘中的目录路径
        :return: Book对象列表
        """
        # 这里是模拟实现，在实际应用中会调用百度云盘API
        # 为演示目的，我们返回一些示例书籍
        
        # 模拟从百度云盘获取的数据
        url = "https://pan.baidu.com/rest/2.0/xpan/file?method=list&dir={}&access_token={}&web=1&pfolder=1".format(directory_path, self.access_token)

        payload = {}
        files = {}
        headers = {
          'User-Agent': 'pan.baidu.com'
        }

        response = requests.request("GET", url, headers=headers, data = payload, files = files)
        response_text = response.content.decode('unicode-escape')
        print(response_text)
        json_data = json.loads(response.text)
        raw_book_list = json_data.get("list", [])

        # sample_books = [
        #     {
        #         "id": "1",
        #         "title": "Python编程：从入门到实践",
        #         "file_path": f"{directory_path}/python_crash_course.epub",
        #         "file_format": "epub",
        #         "size": 5242880  # 5MB
        #     },
        #     {
        #         "id": "2",
        #         "title": "算法导论",
        #         "author": "托马斯·科尔曼",
        #         "file_path": f"{directory_path}/introduction_to_algorithms.pdf",
        #         "file_format": "pdf",
        #         "size": 10485760  # 10MB
        #     },
        #     {
        #         "id": "3",
        #         "title": "三体",
        #         "author": "刘慈欣",
        #         "file_path": f"{directory_path}/three_body.txt",
        #         "file_format": "txt",
        #         "size": 2097152  # 2MB
        #     }
        # ]
        
        books = []
        for book_data in raw_book_list:
            book = Book(
                id=book_data["fs_id"],
                title=book_data["server_filename"],
                file_path=book_data["path"],
                file_format=book_data["server_filename"].split(".")[-1],
                size=book_data["size"] / 1000 / 1024,# 转换为MB
                thumb_url=book_data["thumbs"],
            )
            books.append(book)
            
        return books
    
    def download_book(self, book, local_path="./downloads"):
        """
        从百度云盘下载电子书到本地
        :param book: Book对象
        :param local_path: 本地保存路径
        :return: 本地文件路径
        """
        # 确保下载目录存在
        os.makedirs(local_path, exist_ok=True)
        
        # 构造本地文件路径
        filename = os.path.basename(book.file_path)
        local_file_path = os.path.join(local_path, filename)
        
        url = "https://pan.baidu.com/rest/2.0/xpan/multimedia?method=filemetas&fsids=%5B{}%5D&access_token={}&dlink=1&thumb=1".format(book.id, self.access_token)

        payload = {}
        files = {}
        headers = {
          'User-Agent': 'pan.baidu.com'
        }

        response = requests.request("GET", url, headers=headers, data = payload, files = files)
        response_text = response.content.decode('unicode-escape')
        print(response_text)
        json_data = json.loads(response.text)
        # 在实际应用中，这里会通过百度云盘API下载文件
        # 为演示目的，我们创建一个占位文件


        dlink = json_data["list"][0]["dlink"]
        book.dlink = dlink

        payload = {}
        files = {}
        headers = {
          'User-Agent': 'pan.baidu.com'
        }

        download_response = requests.request("GET", dlink+"&access_token="+self.access_token, headers=headers, data = payload, files = files,stream=True)
       ## print(download_response.content.decode('unicode-escape'))
        download_response.raise_for_status()
        with open(local_file_path, "wb") as f:
            for chunk in download_response.iter_content(chunk_size=8192):
                f.write(chunk)
            # f.write(f"作者：{book.author}\n")
            # f.write("这只是一个模拟文件，用于演示百度云盘下载功能。\n")
            # f.write("在实际应用中，这里会有真实的电子书内容。\n")
        
        print(f"已从百度云盘下载书籍：{book.title} 到 {local_file_path}")
        return local_file_path