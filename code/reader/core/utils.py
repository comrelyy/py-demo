"""
工具函数
"""
import os

def format_file_size(size_bytes):
    """
    格式化文件大小显示
    :param size_bytes: 文件大小（字节）
    :return: 格式化后的文件大小字符串
    """
    if size_bytes == 0:
        return "0B"
    
    size_names = ["B", "KB", "MB", "GB", "TB"]
    i = 0
    while size_bytes >= 1024.0 and i < len(size_names) - 1:
        size_bytes /= 1024.0
        i += 1
    
    return f"{size_bytes:.1f}{size_names[i]}"

def validate_baidu_token(token):
    """
    验证百度云盘访问令牌
    :param token: 访问令牌
    :return: 是否有效
    """
    # 在实际应用中，这里会调用百度云盘API验证令牌
    return bool(token) and len(token) > 10

def is_supported_format(file_format):
    """
    检查是否支持的电子书格式
    :param file_format: 文件格式
    :return: 是否支持
    """
    supported_formats = ['txt', 'pdf', 'epub']
    return file_format.lower() in supported_formats