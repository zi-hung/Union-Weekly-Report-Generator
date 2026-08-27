RAW_LINES = [
    "月影,治疗,88",
    "铁锤,坦克,95",
    "",
    "   ,输出,70",
    "风铃,输出,abc",
    "夜刀,输出,101",
    "  青鸟,治疗,76  ",
    "小满,输出,88,备注",
    "星火,坦克,100",
    "白露,治疗,64",
    "黑石,坦克,90",
]


class Member:
    def __init__(self, name, career, score):
        self.name = name
        self.career = career
        self.score = score

    def __str__(self):
        return f"[{self.title()}] {self.name} {self.career} {self.score}"

    def title(self):
        return "成员"

class Star(Member):
    def title(self):
        return "明星队员"

class Guest:
    def __init__(self, name):
        self.name = name

    def title(self):
        return "客串"

    def __str__(self):
        return f"[{self.title()}] {self.name}"





def parse_line(line):
    clean_line_list = line.strip().split(",")
    if len(clean_line_list) != 3:
        raise ValueError("字段数不是3")
    for data in clean_line_list:
        if not data.strip():
            raise ValueError("数据不充分")
    try:
        score = int(clean_line_list[2])
    except ValueError:
        raise ValueError("分数不能转为整数")
    if score < 0 or score > 100:
        raise ValueError("分数超出范围")
    return (clean_line_list[0], clean_line_list[1], score)

print("=== 解析阶段 ===")
valid_list = []
for i, line in enumerate(RAW_LINES, start=1):
    if len(valid_list) == 5:
        print("已达有效记录上限，停止解析")
        break
    count = i
    if not line.strip():
        print(f"第{i}行为空, 已跳过")
        continue
    try:
        record = parse_line(line)
    except ValueError as e:
        print(f"跳过第{i}行: {line} —— 原因: {e}")
    else:
        valid_list.append(record)
        print(f"第{i}行: {record}记录成功")
    finally:
        print(f"已扫描{i}行")


members = []
for name, career, score in valid_list:
    if score >= 90:
        members.append(Star(name, career, score))
    else:
        members.append(Member(name, career, score))
roster = members + [Guest("阿福")]



def summarize(members):
    names_score_dict = {m.name: m.score for m in members}
    career_set = {m.career for m in members}
    great_player_list = [m.name for m in members if m.score >= 80]
    return names_score_dict, career_set, great_player_list



print("=== 周报榜单 ===")
for i, player in enumerate(roster, 1):
    print(f"{i}. {player}")

nsd, cs, gpl = summarize(members)
print("=== 统计 ===")
print(f"共扫描{count}行，收录{len(valid_list)}条有效记录")
print(f"玩家分数: {nsd}")
print(f"职业种类: {cs}")
print(f"优秀玩家: {gpl}")








