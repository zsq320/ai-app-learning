import json
import os


HISTORY_FILE ="history.json"

def save_history(history):
    with open(HISTORY_FILE,"w",encoding="utf-8")as f:
        json.dump(history,f,ensure_ascii=False,indent=2)

def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []
    with open(HISTORY_FILE,"r",encoding="utf-8")as f:
        return json.load(f)


def main():
    history = load_history()
    print("已加载历史记录: ",history)

    while True:
        user_input = input("请输入内容，输入exit退出:").strip()

        if user_input=="exit":
            print("程序已退出")
            break

        if user_input=="":
            continue

        history.append(user_input)
        save_history(history)
        print("当前历史记录:",history)

if __name__=="__main__":
    main()