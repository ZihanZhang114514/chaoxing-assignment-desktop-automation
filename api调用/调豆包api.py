import base64
import requests
from PIL import Image
import io

# -------------------------- 【只改这2个】 --------------------------
API_KEY = "a4ba8135-b1df-410b-872b-46c324cd6663"  # 必须是 sk- 开头的方舟API Key
MODEL_ID = "ep-20260411031238-gkzsp"  # 必须是你创建的【接入点ID】
# ------------------------------------------------------------------
IMG_PATH = "E:/api_images/test.jpeg"
PROMPT = "解题，只输出题号和答案，不同题之间用英文分号连接，形如：1.A;2.B"


# 图片转Base64
def image_to_base64(img_path):
    try:
        with Image.open(img_path) as img:
            buffer = io.BytesIO()
            img = img.convert("RGB")
            img.save(buffer, format="JPEG", quality=80)
            return base64.b64encode(buffer.getvalue()).decode()
    except:
        print("图片错误")
        return None


# 调用API
def call_doubao_vision(prompt, img_b64):
    url = "https://ark.cn-beijing.volces.com/api/v3/chat/completions"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": MODEL_ID,  # 这里是接入点ID，不是模型名！
        "messages": [{
            "role": "user",
            "content": [
                {"type": "text", "text": prompt},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{img_b64}"}}
            ]
        }]
    }
    return requests.post(url, headers=headers, json=data).json()


# 主程序
if __name__ == "__main__":
    img_b64 = image_to_base64(IMG_PATH)
    res = call_doubao_vision(PROMPT, img_b64)

    print("API返回：", res)
    if "choices" in res:
        print("\n✅ 答案：", res["choices"][0]["message"]["content"])
    else:
        print("\n❌ 失败")