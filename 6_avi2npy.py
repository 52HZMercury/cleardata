import cv2
import numpy as np
import os
import glob

# --- 1. 配置参数 ---

# 视频文件所在的 *根* 目录
# 脚本会递归搜索这个目录下的所有子文件夹
INPUT_DIR = "D:/文档/资料/胶带/myLab/数据集/Provincial_Hospital_1"

# 你希望保存 NPY 文件的 *根* 目录
# 脚本会自动在这里创建 '1', '2' 等子文件夹
OUTPUT_DIR = "D:/文档/资料/胶带/myLab/数据集/Provincial_Hospital_1_npy_32F"

# 目标图像尺寸
TARGET_SIZE = (224, 224)  # (宽度, 高度)

# 是否转换为灰度图
CONVERT_TO_GRAY = False

# 目标帧数
TARGET_FRAMES = 32

# --- 2. 确保输出根目录存在 ---
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)
    print(f"创建了输出根目录: {OUTPUT_DIR}")


def process_video(video_path, output_dir):
    """
    处理单个视频文件 (AVI 或 MP4)，提取 TARGET_FRAMES 帧，
    并将其保存为 .npy 文件。
    保存格式为 (C, T, H, W)。
    """
    try:
        # 获取视频文件名（不含扩展名）
        video_filename = os.path.basename(video_path)
        video_name_without_ext = os.path.splitext(video_filename)[0]

        # 优化日志，显示相对路径
        print(f"\n--- 正在处理: {os.path.relpath(video_path, INPUT_DIR)} ---")

        # 1. 打开视频文件
        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            print(f"错误: 无法打开视频文件 {video_path}")
            return

        frames_list = []
        frame_count = 0

        # 2. 逐帧读取和处理
        while frame_count < TARGET_FRAMES:
            ret, frame = cap.read()

            # 如果视频流提前结束
            if not ret:
                if frame_count == 0:
                    print(f"警告: 视频 {video_filename} 中没有帧或无法读取。")
                    cap.release()
                    return
                else:
                    print(f"视频流在第 {frame_count} 帧结束。")
                    break

            # 3. 转换为灰度
            if CONVERT_TO_GRAY:
                if frame.shape[2] == 3:
                    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

            # 4. 调整帧大小
            frame_resized = cv2.resize(frame, TARGET_SIZE, interpolation=cv2.INTER_AREA)

            frames_list.append(frame_resized)
            frame_count += 1

        cap.release()

        # 5. 检查是否需要补帧（重复最后一帧）
        if 0 < frame_count < TARGET_FRAMES:
            num_to_pad = TARGET_FRAMES - frame_count
            last_frame = frames_list[-1]  # 获取已有的最后一帧
            padding = [last_frame] * num_to_pad
            frames_list.extend(padding)
            print(f"帧数不足 {TARGET_FRAMES}。已重复最后 1 帧 {num_to_pad} 次。")

        # 6. 转换为 NumPy 数组
        video_array = np.array(frames_list)

        # 7. 统一通道维度 (C, T, H, W)
        if CONVERT_TO_GRAY:
            # (T, H, W) -> (1, T, H, W)
            video_array = np.expand_dims(video_array, axis=0)
        else:
            # (T, H, W, C) -> (C, T, H, W)
            video_array = np.transpose(video_array, (3, 0, 1, 2))

        # 8. 构建输出路径并保存 NPY 文件
        output_npy_path = os.path.join(output_dir, f"{video_name_without_ext}.npy")

        np.save(output_npy_path, video_array.astype(np.uint8))

        print(f"处理完成。共 {len(frames_list)} 帧。")
        print(f"最终数组形状: {video_array.shape}")
        print(f"已保存到: {output_npy_path}")

    except Exception as e:
        print(f"处理 {video_path} 时发生错误: {e}")


def main():
    """
    主函数，递归查找所有 AVI 和 MP4 文件并处理它们，
    同时在输出目录中保持原始的子文件夹结构。
    """

    # --- 修改部分开始：支持多种扩展名 ---
    extensions = ['*.avi', '*.mp4']
    video_files = []

    print(f"正在搜索 {INPUT_DIR} 及其子目录下的视频文件...")

    for ext in extensions:
        search_pattern = os.path.join(INPUT_DIR, '**', ext)
        # 将找到的文件列表合并到 video_files 中
        found_files = glob.glob(search_pattern, recursive=True)
        video_files.extend(found_files)
    # --- 修改部分结束 ---

    if not video_files:
        print(f"在 {INPUT_DIR} 及其子目录中未找到 .avi 或 .mp4 文件。")
        return

    # 去重（虽然 glob 通常不会重复，但为了保险）并排序，保证处理顺序一致
    video_files = sorted(list(set(video_files)))

    print(f"总共找到了 {len(video_files)} 个视频文件。开始处理...")

    for video_path in video_files:
        # 2. 计算相对路径
        relative_path = os.path.relpath(video_path, INPUT_DIR)

        # 3. 提取相对目录
        relative_dir = os.path.dirname(relative_path)

        # 4. 构建最终的目标输出目录
        target_output_dir = os.path.join(OUTPUT_DIR, relative_dir)

        # 5. 确保这个子目录存在
        if not os.path.exists(target_output_dir):
            os.makedirs(target_output_dir)
            # print(f"创建了子目录: {target_output_dir}") # 减少刷屏，暂时注释掉

        # 6. 调用处理函数
        process_video(video_path, target_output_dir)

    print("\n--- 所有视频处理完毕 ---")


if __name__ == "__main__":
    # --- 确保路径正确 ---
    if INPUT_DIR == "/workdir2/cn24/data/Provincial_Hospital_100/avi_data":
        print("=" * 50)
        print("提示：正在使用脚本中预设的 INPUT_DIR 和 OUTPUT_DIR。")
        print(f"INPUT_DIR: {INPUT_DIR}")
        print(f"OUTPUT_DIR: {OUTPUT_DIR}")
        print("=" * 50)
        main()
    elif INPUT_DIR == "path/to/your/avi_root_folder":
        print("=" * 50)
        print("错误：请先在脚本顶部修改 INPUT_DIR 和 OUTPUT_DIR 变量！")
        print("=" * 50)
    else:
        main()