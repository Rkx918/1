chinese=float（input("语文成绩:")
math=float（input("数学成绩:")
english=float（input("英语成绩:")
average=(chinese+math+english)/3
print(f"平均分：{average:.1f}")
if average>=90:
   level="优秀"
elif average>=80:
   level="良好"
elif average>=60:
   level="及格"
else:
   level="不及格"
print(f"成绩等级:{level}")
