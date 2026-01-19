import os
import shutil


def extract_six_view_files(root_directory):
    """
    将子文件夹提取出来
    遍历病历号文件夹，将'六切面'或'六切面1'子文件夹中的文件提取到病历号文件夹中
    """
    # 遍历根目录中的所有项目
    for item in os.listdir(root_directory):
        item_path = os.path.join(root_directory, item)

        # 只处理目录且目录名为7位数字（病历号格式）
        if os.path.isdir(item_path) and item.isdigit() and len(item) == 7:
            medical_record_number = item

            # 查找'六切面'或'六切面1'子文件夹
            six_view_folders = ['六切面', '六切面1']

            for view_folder_name in six_view_folders:
                view_folder_path = os.path.join(item_path, view_folder_name)

                # 如果找到了对应的子文件夹
                if os.path.exists(view_folder_path) and os.path.isdir(view_folder_path):
                    try:
                        # 遍历子文件夹中的所有文件
                        for file_item in os.listdir(view_folder_path):
                            source_file_path = os.path.join(view_folder_path, file_item)
                            destination_file_path = os.path.join(item_path, file_item)

                            # 移动文件到病历号文件夹
                            if os.path.isfile(source_file_path):
                                # 如果目标文件已存在，添加前缀避免冲突
                                if os.path.exists(destination_file_path):
                                    base_name, ext = os.path.splitext(file_item)
                                    new_file_name = f"{base_name}_{view_folder_name}{ext}"
                                    destination_file_path = os.path.join(item_path, new_file_name)

                                shutil.move(source_file_path, destination_file_path)
                                print(f"已移动文件: {file_item} from '{view_folder_name}' to '{medical_record_number}'")

                        # 移动完文件后删除空的子文件夹（可选）
                        # os.rmdir(view_folder_path)
                        # print(f"已删除空文件夹: {view_folder_name}")

                    except Exception as e:
                        print(f"处理文件夹 '{view_folder_name}' 时出错: {e}")

            print(f"完成处理病历号文件夹: {medical_record_number}")


if __name__ == "__main__":
    # 设置根目录路径
    directory_path = r"D:/文档/资料/胶带/myLab/数据集/1月工科101例"

    # 确认操作
    print(f"\n将在以下目录执行文件提取操作: {os.path.abspath(directory_path)}")
    confirm = input("确认继续吗？(y/N): ").strip().lower()

    if confirm == 'y':
        extract_six_view_files(directory_path)
        print("\n文件提取操作完成！")
    else:
        print("操作已取消。")
