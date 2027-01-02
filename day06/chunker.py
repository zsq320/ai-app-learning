def split_by_heading(text):  #按二级标题切断
    sections = []   # 存切好的段
    current = []    # 当前段的行
    heading = "开头"    # 当前段的标题，第一段没有##标题
    for line in text.splitlines():  # 逐行扫描
        if line.startswith("## ") and current:  # 遇到新标题且当前段不为空
            sections.append({"heading": heading,"text":"\n".join(current)}) # 存段：标题＋内容
            current = []    # 开新段
            heading = line[3:].strip() # 新标题去掉##和空格
        current.append(line)    # 当前行加入当前段
    if current:     # 循环结束还有剩余
        sections.append({"heading": heading, "text": "\n".join(current)}) # 存最后一段
    return sections     # 返回所有段


with open("day06/test_doc.md",encoding="utf-8") as f:     #打开测试文档
    text = f.read()     # 读全部内容

sections =  split_by_heading(text)     # 按标题切段
for i,s in enumerate(sections):   # 逐段打印
    print(f"---第{i+1}段 标题:{s['heading']}({len(s['text'])}字)---")   # 打印标题和字数
