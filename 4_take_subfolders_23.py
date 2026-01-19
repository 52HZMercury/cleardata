import os
import shutil


def extract_numbered_subfolders(root_directory):
    """
    遍历病历号文件夹，将'病历号_2'或'病历号_3'子文件夹提取到与病历号文件夹同级的位置
    """
    # 遍历根目录中的所有项目
    for item in os.listdir(root_directory):
        item_path = os.path.join(root_directory, item)

        # 只处理目录且目录名为7位数字（病历号格式）
        if os.path.isdir(item_path) and item.isdigit() and len(item) == 7:
            medical_record_number = item

            # 查找需要提取的子文件夹模式
            target_patterns = [f"{medical_record_number}_2", f"{medical_record_number}_3"]

            for pattern in target_patterns:
                subfolder_path = os.path.join(item_path, pattern)

                # 如果目标子文件夹存在
                if os.path.exists(subfolder_path) and os.path.isdir(subfolder_path):
                    # 构建新的目标路径（与病历号文件夹同级）
                    new_path = os.path.join(root_directory, pattern)

                    try:
                        # 移动文件夹到与病历号文件夹同级的位置
                        shutil.move(subfolder_path, new_path)
                        print(f"成功提取文件夹: '{item}\\{pattern}' -> '{pattern}'")
                    except Exception as e:
                        print(f"提取 '{item}\\{pattern}' 失败: {e}")

    print("文件夹提取操作完成！")


if __name__ == "__main__":
    # 设置根目录路径
    directory_path = r"D:/文档/资料/胶带/myLab/数据集/1月工科101例"

    # 确认操作
    print(f"\n将在以下目录执行文件夹提取操作: {os.path.abspath(directory_path)}")
    confirm = input("确认继续吗？(y/N): ").strip().lower()

    if confirm == 'y':
        extract_numbered_subfolders(directory_path)
        print("\n提取操作完成！")
    else:
        print("操作已取消。")
