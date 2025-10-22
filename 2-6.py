year=int(input())
#int()函式將輸入的字串轉換為整數
if (year%4==0 and year%100!=0) or (year%400==0):
    # %表示取餘數的運算符號 !=表示不等於 ==表示等於
    print(f"{year} is Leap year")
    #f字串前加f表示格式化字串，可以直接在字串中使用大括號{}包住變數或表達式來插入其值
    #  float用於將輸入的字串轉換為浮點數
else:
    print("Common year")