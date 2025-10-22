score=float(input())
# float用於將輸入的字串轉換為浮點數
#Score是變數，用於存儲使用者輸入的分數
if score>=90:
    #>=表示大於等於  ==表示等於 !=表示不等於 <<表示小於 <=表示小於等於 >>表示大於
    print("A")
elif 90>score>=75: 
    #90>score>=75表示分數在75到90之間包含75但不包含90
    print("B")
elif 75>score>=50:
    print("C")
else:
    print("F")
    #else表示其他情況
#這段程式碼的作用是根據使用者輸入的分數score，判斷並輸出對應的等級A、B、C或F