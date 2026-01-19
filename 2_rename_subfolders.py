import os


def rename_six_view_folders(root_directory):
    """
    这个需要执行两次分别重命名六切面2文件夹或者六切面3文件夹

    遍历病历号文件夹，将'六切面2'子文件夹重命名为'病历号_2'
    """
    # 遍历根目录中的所有项目
    for item in os.listdir(root_directory):
        item_path = os.path.join(root_directory, item)

        # 只处理目录且目录名为7位数字（病历号格式）
        if os.path.isdir(item_path) and item.isdigit() and len(item) == 7:
            medical_record_number = item

            # 构建'六切面2'子文件夹路径
            # six_view_folder_path = os.path.join(item_path, '六切面2')
            six_view_folder_path = os.path.join(item_path, '六切面3')

            # 如果'六切面2'子文件夹存在
            if os.path.exists(six_view_folder_path) and os.path.isdir(six_view_folder_path):
                # 构建新的文件夹名称
                # new_folder_name = f"{medical_record_number}_2"
                new_folder_name = f"{medical_record_number}_3"
                new_folder_path = os.path.join(item_path, new_folder_name)

                try:
                    # 重命名文件夹
                    os.rename(six_view_folder_path, new_folder_path)
                    # print(f"成功重命名: '{item}\\六切面2' -> '{item}\\{new_folder_name}'")
                    print(f"成功重命名: '{item}\\六切面3' -> '{item}\\{new_folder_name}'")
                except Exception as e:
                    # print(f"重命名 '{item}\\六切面2' 失败: {e}")
                    print(f"重命名 '{item}\\六切面3' 失败: {e}")

    print("文件夹重命名操作完成！")


if __name__ == "__main__":
    # 设置根目录路径
    directory_path = r"D:/文档/资料/胶带/myLab/数据集/1月工科101例"

    # 确认操作
    print(f"\n将在以下目录执行重命名操作: {os.path.abspath(directory_path)}")
    confirm = input("确认继续吗？(y/N): ").strip().lower()

    if confirm == 'y':
        rename_six_view_folders(directory_path)
        print("\n重命名操作完成！")
    else:
        print("操作已取消。")
