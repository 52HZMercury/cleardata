import os
import re


def rename_folders_to_medical_record_numbers(root_directory):
    """
    将指定目录下的文件夹按照病历号进行重命名
    匹配三种格式：
    1. 26-2386942-杜树德 -> 2386942
    2. WM-259-熊其万-2479349 -> 2479349
    3. 104-曹必绪-2452358-六切面 -> 2452358
    """
    # 遍历根目录中的所有项目
    for item in os.listdir(root_directory):
        item_path = os.path.join(root_directory, item)

        # 只处理目录
        if os.path.isdir(item_path):
            medical_record_number = None

            # 格式1: 数字-病历号-姓名 (如 26-2386942-杜树德)
            match1 = re.match(r'^\d+-(\d{7})-.+$', item)

            # 格式2: 字母数字-数字-姓名-病历号 (如 WM-259-熊其万-2479349)
            match2 = re.match(r'^[A-Z\d]+-\d+-.+-(\d{7})$', item)

            # 格式3: 数字-姓名-病历号-描述 (如 104-曹必绪-2452358-六切面)
            match3 = re.match(r'^\d+-.+-(\d{7})-.+$', item)

            if match1:
                medical_record_number = match1.group(1)
            elif match2:
                medical_record_number = match2.group(1)
            elif match3:
                medical_record_number = match3.group(1)

            # 如果找到匹配的病历号，则重命名文件夹
            if medical_record_number:
                new_path = os.path.join(root_directory, medical_record_number)

                # 检查目标文件夹是否已存在
                if not os.path.exists(new_path):
                    try:
                        os.rename(item_path, new_path)
                        print(f"成功: '{item}' -> '{medical_record_number}'")
                    except Exception as e:
                        print(f"失败: '{item}' 重命名出错: {e}")
                else:
                    # 如果目标已存在，但旧文件夹名不是纯病历号，则提示
                    if item != medical_record_number:
                        print(f"警告: 目标 '{medical_record_number}' 已存在，跳过 '{item}'")
            else:
                print(f"跳过: '{item}' (不符合任何匹配规则)")


if __name__ == "__main__":
    # 指定路径
    directory_path = "D:/文档/资料/胶带/myLab/数据集/1月工科101例"

    if not os.path.exists(directory_path):
        print(f"错误: 路径不存在 '{directory_path}'")
    else:
        print(f"\n将在以下目录执行重命名操作: {os.path.abspath(directory_path)}")
        confirm = input("确认继续吗？(y/N): ").strip().lower()

        if confirm == 'y':
            rename_folders_to_medical_record_numbers(directory_path)
            print("\n重命名操作完成！")
        else:
            print("操作已取消。")