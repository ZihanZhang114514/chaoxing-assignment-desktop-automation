import winsound
from ultralytics import YOLO
import pyautogui
import cv2
import numpy as np
import requests
import base64
import time
#from volcenginesdkarkruntime import Ark

# ===================== 你只改这里 =====================
# 注意：火山方舟API Key必须以 ak- 开头！
DOUBAN_API_KEY = "ak-a4ba8135-b1df-410b-872b-46c324cd6663"  # 补全ak-前缀
MODEL_PATH = "auto_exam.pt"  # 你的YOLO模型路径
# 题目区域坐标（根据你的屏幕调整）
QUESTION_REGION = (200, 150, 1100, 350)  # x, y, width, height
# ======================================================

# 加载YOLO模型
model = YOLO(MODEL_PATH)


def img_to_base64(img):
    """将OpenCV图片转为base64字符串（适配豆包API）"""
    # 压缩图片（避免超过API大小限制）
    encode_param = [cv2.IMWRITE_PNG_COMPRESSION, 9]
    _, buffer = cv2.imencode('.png', img, encode_param)
    # 转base64并解码为字符串
    base64_str = base64.b64encode(buffer).decode('utf-8')
    return base64_str


def get_answer_from_doubao(img_base64):
    """调用豆包多模态API，识别题目并返回答案（A/B/C/D）"""
    # API请求头（必须包含Authorization和Content-Type）
    headers = {
        "Authorization": f"Bearer {DOUBAN_API_KEY}",
        "Content-Type": "application/json; charset=utf-8"
    }
    # API请求体（严格按火山方舟格式）
    data = {
        "model": "Doubao-Seed-1.8",  # 正确的多模态模型名
        "messages": [
            {
                "role": "user",
                "content": [
                    # 图片部分：base64格式
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/png;base64,{img_base64}"
                        }
                    },
                    # 指令部分：明确要求只返回字母
                    {
                        "type": "text",
                        "text": """请识别图片中的选择题，并给出正确答案。
要求：只返回A/B/C/D中的一个字母，不要任何解释、空格或其他字符。
如果无法识别，返回'X'。"""
                    }
                ]
            }
        ],
        "temperature": 0.0  # 固定温度，确保答案稳定
    }

    try:
        # 发送POST请求（超时时间10秒）
        response = requests.post(
            url="https://ark.cn-beijing.volces.com/api/v3/chat/completions",
            headers=headers,
            json=data,
            timeout=10
        )
        # 打印响应状态（方便调试）
        print(f"📡 API响应状态码：{response.status_code}")

        # 检查响应是否成功
        if response.status_code != 200:
            print(f"❌ API请求失败：{response.text}")
            return "X"

        # 解析JSON响应
        resp_json = response.json()
        # 提取答案（严格按结构取值）
        answer = resp_json.get("choices", [{}])[0].get("message", {}).get("content", "X")
        # 清洗答案（只保留A/B/C/D/X）
        answer = answer.strip().upper()
        if answer not in ["A", "B", "C", "D", "X"]:
            print(f"⚠️  答案格式异常：{answer}，自动转为X")
            return "X"
        return answer

    except requests.exceptions.Timeout:
        print("❌ API请求超时")
        return "X"
    except KeyError as e:
        print(f"❌ 解析响应失败：缺少字段 {e}，响应内容：{resp_json}")
        return "X"
    except Exception as e:
        print(f"❌ 调用API出错：{str(e)}")
        return "X"


def capture_question_img():
    """截取题目区域的截图（转为OpenCV格式）"""
    print(f"📸 截取题目区域：{QUESTION_REGION}")
    # PyAutoGUI截图（region=(x,y,width,height)）
    screenshot = pyautogui.screenshot(region=QUESTION_REGION)
    # 转换为OpenCV格式（RGB→BGR）
    img = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
    return img


def click_by_yolo(target_label):
    """使用YOLO识别目标并点击中心位置"""
    print(f"🎯 YOLO识别目标：{target_label}")
    # 截取全屏
    screen = pyautogui.screenshot()
    frame = cv2.cvtColor(np.array(screen), cv2.COLOR_RGB2BGR)
    # YOLO推理
    results = model(frame, conf=0.5)  # 置信度0.5，过滤低精度识别

    # 遍历识别结果
    for box in results[0].boxes:
        cls_id = int(box.cls.item())
        label = model.names[cls_id]
        if label == target_label:
            # 计算目标中心坐标
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            cx = (x1 + x2) / 2
            cy = (y1 + y2) / 2
            # 移动鼠标并点击
            pyautogui.moveTo(cx, cy, duration=0.2)  # 平滑移动
            pyautogui.click(cx, cy)
            print(f"✅ 成功点击 {target_label}，坐标：({cx}, {cy})")
            return True
    print(f"❌ YOLO未识别到 {target_label} 标签")
    return False


def auto_do_one_question():
    """完成单题的完整流程：截图→识别→点击→下一题"""
    try:
        # 1. 截取题目截图
        question_img = capture_question_img()
        if question_img is None:
            print("❌ 截图失败，跳过本题")
            return False

        # 2. 转base64并调用豆包API
        img_base64 = img_to_base64(question_img)
        print("🤖 调用豆包API识别题目...")
        ans = get_answer_from_doubao(img_base64)
        print(f"✅ 豆包返回答案：{ans}")

        # 3. 如果答案有效，点击对应选项
        if ans in ["A", "B", "C", "D"]:
            click_success = click_by_yolo(ans)
            if not click_success:
                return False
        else:
            print("❌ 答案无效，跳过点击")
            return False

        # 4. 点击下一题按钮
        time.sleep(0.8)  # 等待点击生效
        print("➡️  点击下一题按钮")
        click_by_yolo("下一题")
        time.sleep(1.2)  # 等待页面加载

        return True

    except Exception as e:
        print(f"❌ 处理单题出错：{str(e)}")
        return False


# ===================== 主程序 =====================
if __name__ == "__main__":
    print("=" * 50)
    print("🔥 全自动刷题程序即将启动！")
    print("⚠️  5秒后开始，请确保答题页面在前台！")
    print("=" * 50)
    time.sleep(5)
    # 提示音
    winsound.Beep(1200, 1000)

    print("\n🚀 程序启动中...（按Ctrl+C停止）")
    try:
        count = 0
        while True:
            count += 1
            print(f"\n===== 处理第 {count} 题 =====")
            success = auto_do_one_question()
            if not success:
                print(f"⚠️  第 {count} 题处理失败，重试中...")
                time.sleep(2)
    except KeyboardInterrupt:
        print("\n🛑 用户手动停止程序")
    finally:
        print(f"\n📊 程序结束，共处理 {count} 题")
        winsound.Beep(800, 500)