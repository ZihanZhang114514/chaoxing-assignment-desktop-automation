# 学习通作业桌面自动化实验

基于 Python 的 Windows 桌面自动化实验：从屏幕读取选择题答案区域，用 OCR 识别选项，再用 YOLO 识别题目选项按钮并点击，尝试切换到下一题。项目包含一个不使用 YOLO 的模板匹配实验脚本。

> 这是个人实验代码，依赖特定屏幕布局和外部程序，不能开箱即用。请遵守平台规则与所在学校的学术诚信要求。

## 文件

- `main.py`：YOLO + EasyOCR 的主流程。
- `exam_without _YOLO.py`：不用 YOLO 的备选实验。
- `esayocr.py`、`code_20260318.py`：OCR 和语音识别的小实验。
- `next_question.png`、`next_English.png`：界面定位参考图。

## 环境与准备

1. 使用 Windows 和 Python 3.10 或更新版本，创建虚拟环境。
2. 安装依赖：`pip install -r requirements.txt`。PyTorch 的安装方式应按本机 CPU/CUDA 环境选择。
3. 自行准备有权使用的 YOLO 模型文件 `best.pt`，放在脚本同目录；仓库不提供模型权重。
4. 检查 `main.py` 中的 `ocr_answer_from_doubao()` 截图区域、`send_serial()` 的 `COM4`、`play_ask_audio()` 和 `command()` 使用的播放器及音频文件。音频文件不包含在仓库中，需要自行准备并调整代码。
5. 在需要操作的桌面界面上运行 `python main.py`。脚本会移动鼠标并点击，运行前请确认界面和坐标。

## 已知限制

- 坐标 `(2095, 330, 391, 198)` 针对原开发环境，其他分辨率需要修改。
- 主流程依赖 PotPlayer、音频文件和 `COM4` 串口设备；缺失时需修改相应函数。
- OCR 通过外部答案界面的截图读取字母，识别结果可能出错；代码未经跨设备验证。
- `exam_without _YOLO.py` 为独立实验，并非完整替代主流程。

## 授权

当前未附开源许可证。代码可公开查看；如需授予复制、修改和再分发权限，应由版权所有者另行添加许可证。
