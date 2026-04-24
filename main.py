#导入库
import requests
import json
#=========
#配置信息
#=========
from config import API_KEY, BASE_URL, MODEL_EP

headers = {
    "Authorization": API_KEY,
    "Content-Type": "application/json"
}
#==============
#核心函数:AI分析游戏表现
#==============
def analyze_game_performance(player_info: str) -> dict:
    # 构造提示词
    prompt = f"""你是一名专业电竞分析师.请分析玩家的游戏表现,只返回JSON格式,不要多余文字,结构如下:
    {{
        "优点": "xxx",
        "缺点": "xxx",
        "关键英雄": "xxx",
        "改进建议": "xxx"
    }}
    玩家信息: {player_info}"""
    data = {
         "model": MODEL_EP,
         "messages": [{"role": "user", "content":prompt}]


     }
    #发送请求
    response = requests.post(BASE_URL,json=data,headers=headers)
    result = response.json()
    #解析结果
    if "choices" in result:
       try:
          analysis_result = json.loads(result["choices"][0]["message"]["content"])
    
          return analysis_result
       except json.JSONDecodeError:
          return {"error":"AI返回格式错误,请重试"}
    
    else:
         return {"error":"API调用失败,请检查配置"}
#===============
#主函数:用户交互入口
#===============

def main():
    print("====AI电竞对局分析工具====")
    print("请输入你的游戏表现描述")
    player_input = input("玩家描述:")
    print("\nAI正在分析中...\n")
    result = analyze_game_performance(player_input)
    if "error" in result:
        print("❌ 分析失败",result["error"])
    else:
        print("====分析结果====")
        print(f"√ 优点:{result['优点']}")
        print(f"√ 缺点:{result['缺点']}")
        print(f"关键英雄:{result['关键英雄']}")
        print(f"改进建议:{result['改进建议']}")
#===========
#程序入口
#===========
if __name__=="__main__":
    main()
        