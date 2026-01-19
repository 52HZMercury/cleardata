import os
import re

import os
import re


def rename_A2C_files_in_numbered_folders(root_directory):
    """
    因为含有多个切面的数据  因此需要多次修改正则表达式匹配对A2C A3C A4C PMASX等相关文件进行重命名
    遍历病历号文件夹和病历号_2或病历号_3文件夹，将其中的A2C相关文件统一命名为A2C.avi
    """
    # 遍历根目录中的所有项目
    for item in os.listdir(root_directory):
        item_path = os.path.join(root_directory, item)

        # 处理两种类型的目录：病历号文件夹 和 病历号_2/病历号_3文件夹
        if os.path.isdir(item_path):
            is_medical_record_folder = re.match(r'^\d{7}$', item)  # 病历号文件夹 (如 2386942)
            is_numbered_folder = re.match(r'^\d{7}_[23]$', item)  # 病历号_2或病历号_3文件夹

            if is_medical_record_folder or is_numbered_folder:
                # 遍历文件夹中的所有文件
                for file_item in os.listdir(item_path):
                    file_path = os.path.join(item_path, file_item)

                    # 只处理.avi文件
                    if os.path.isfile(file_path) and (file_item.lower().endswith('.avi')):
                        # 匹配A2C相关文件名模式
                        # 匹配 A2C(1).avi, A2C(2).avi 等格式
                        if re.match(r'^A2C\(1\).avi$', file_item):
                            # 构建新的文件路径
                            new_file_path = os.path.join(item_path, 'A2C.avi')

                            try:
                                # 如果目标文件已存在，先删除原文件避免冲突
                                if os.path.exists(new_file_path):
                                    os.remove(new_file_path)
                                    print(f"已删除已存在的文件: {item}/A2C.avi")

                                # 重命名文件
                                os.rename(file_path, new_file_path)
                                print(f"成功重命名: '{item}/{file_item}' -> '{item}/A2C.avi'")
                            except Exception as e:
                                print(f"重命名 '{item}/{file_item}' 失败: {e}")

    print("A2C文件重命名操作完成！")


if __name__ == "__main__":
    # 设置根目录路径
    directory_path = r"D:\文档\资料\胶带\myLab\数据集\1月工科101例"

    # 确认操作
    print(f"\n将在以下目录执行A2C文件重命名操作: {os.path.abspath(directory_path)}")
    confirm = input("确认继续吗？(y/N): ").strip().lower()

    if confirm == 'y':
        rename_A2C_files_in_numbered_folders(directory_path)
        print("\n重命名操作完成！")
    else:
        print("操作已取消。")
