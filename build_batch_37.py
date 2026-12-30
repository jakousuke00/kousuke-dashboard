# -*- coding: utf-8 -*-
import os
import json
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
JSON_DIR = os.path.join(BASE_DIR, "json_data")
BATCHES_DIR = os.path.join(JSON_DIR, "batches")
os.makedirs(BATCHES_DIR, exist_ok=True)

# 2026-12-30 電子檢測驗證服務產業報告 & 萬寶晚報 籌碼資料
chips_list = [
    # ================= 2026-12-30 電子檢測驗證服務產業報告 (7檔表列) =================
    {"stock_id": "6146", "stock_name": "耕興", "date": "2026-12-30", "category": "電子檢測驗證報告外資/法人買超第1 / 三大法人合計買超(上櫃金額第10)", "detail": "12/30漲6.8%收236.50元貼近52週高點241元(近5日+9.74%、近20日+12.1%)；近5日外資買超484張、法人合計買超555張居表列最多(近20日法人+1,899張)；本日上櫃三大法人買超272張(+0.64億元)"},
    {"stock_id": "6840", "stock_name": "東研信超", "date": "2026-12-30", "category": "電子檢測驗證報告外資買超", "detail": "12/30收63.00元(近5日+7.14%居表列第2)；近5日外資買超21張"},
    {"stock_id": "3289", "stock_name": "宜特", "date": "2026-12-30", "category": "電子檢測驗證報告土洋分歧(投信買/外資賣)", "detail": "12/30收106.50元(近5日+1.43%)；近5日投信買超217張、外資賣超90張"},
    {"stock_id": "6830", "stock_name": "汎銓", "date": "2026-12-30", "category": "電子檢測驗證報告外資買超", "detail": "12/30收328.00元(近5日+1.39%、近20日成交56.4億占細分類過半)；近5日外資買超247張"},
    {"stock_id": "2459", "stock_name": "敦吉", "date": "2026-12-30", "category": "電子檢測驗證報告外資/法人賣超", "detail": "12/30收60.00元(近5日+0.67%、近20日+9.9%)；近5日外資賣超69張，近20日法人賣超489張"},
    {"stock_id": "3587", "stock_name": "閎康", "date": "2026-12-30", "category": "電子檢測驗證報告外資微賣", "detail": "12/30收165.00元(近5日-1.49%、今年-9.2%)；近5日外資賣超49張"},
    {"stock_id": "3138", "stock_name": "耀登", "date": "2026-12-30", "category": "電子檢測驗證報告外資微賣", "detail": "12/30收73.80元(近5日-6.58%為表列唯一跌逾5%)；近5日外資賣超9張"},

    # ================= 2026-12-30 外資連續買超 TOP 10 (排序:天數) =================
    {"stock_id": "6579", "stock_name": "研揚", "date": "2026-12-30", "category": "外資連續買超TOP1(連21天)", "detail": "外資連21天買超，累計+2,298張(+3.92億元)"},
    {"stock_id": "3293", "stock_name": "鈊象", "date": "2026-12-30", "category": "外資連續買超TOP2(連17天) / 三大法人合計買超(上櫃金額第8)", "detail": "外資連17天買超累計+14,401張(+116.94億元)；本日上櫃三大法人買超151張(+1.23億元)"},
    {"stock_id": "2912", "stock_name": "統一超", "date": "2026-12-30", "category": "外資連續買超TOP3(連17天)", "detail": "外資連17天買超，累計+6,759張(+13.72億元)"},
    {"stock_id": "7867", "stock_name": "特力屋", "date": "2026-12-30", "category": "外資連續買超TOP4(連17天)", "detail": "外資連17天買超，累計+1,077張(+0.58億元)"},
    {"stock_id": "2633", "stock_name": "台灣高鐵", "date": "2026-12-30", "category": "外資連續買超TOP5(連16天)", "detail": "外資連16天買超，累計+21,964張(+5.46億元)"},
    {"stock_id": "2618", "stock_name": "長榮航", "date": "2026-12-30", "category": "外資連續買超TOP6(連14天) / 三大法人合計買超(上市張數第8) / 主動型ETF加碼第6", "detail": "外資連14天買超累計+214,388張(+101.83億元)；本日上市三大法人買超3,212張(+1.53億元)；主動ETF加碼+1,000張(5檔持有27,921張)"},
    {"stock_id": "4915", "stock_name": "致伸", "date": "2026-12-30", "category": "外資連續買超TOP7(連14天) / 投信連續賣超TOP1(連20天)", "detail": "土洋對作明顯：外資連14天買超累計+44,578張(+20.6億元)，投信連20天賣超累計-54,511張(-25.18億元)"},
    {"stock_id": "3520", "stock_name": "華盈", "date": "2026-12-30", "category": "外資連續買超TOP8(連14天)", "detail": "外資連14天買超，累計+77張(+0.01億元)"},
    {"stock_id": "2379", "stock_name": "瑞昱", "date": "2026-12-30", "category": "外資連續買超TOP9(連13天) / 主動型ETF加碼第19", "detail": "外資連13天買超累計+27,383張(+251.1億元)；主動ETF加碼+100張(7檔持有1,660張)"},
    {"stock_id": "3211", "stock_name": "順達", "date": "2026-12-30", "category": "外資連續買超TOP10(連12天)", "detail": "外資連12天買超，累計+6,044張(+9.79億元)"},

    # ================= 2026-12-30 外資連續賣超 TOP 10 (排序:天數) =================
    {"stock_id": "1434", "stock_name": "福懋", "date": "2026-12-30", "category": "外資連續賣超TOP1(連33天)", "detail": "外資連33天賣超，累計-14,806張(-2.25億元)"},
    {"stock_id": "1909", "stock_name": "榮成", "date": "2026-12-30", "category": "外資連續賣超TOP2(連29天)", "detail": "外資連29天賣超，累計-23,768張(-1.92億元)"},
    {"stock_id": "4126", "stock_name": "太醫", "date": "2026-12-30", "category": "外資連續賣超TOP3(連26天)", "detail": "外資連26天賣超，累計-1,072張(-0.78億元)"},
    {"stock_id": "2889", "stock_name": "國票金", "date": "2026-12-30", "category": "外資連續賣超TOP4(連17天)", "detail": "外資連17天賣超，累計-32,322張(-4.4億元)"},
    {"stock_id": "8927", "stock_name": "北基", "date": "2026-12-30", "category": "外資連續賣超TOP5(連17天)", "detail": "外資連17天賣超，累計-349張(-0.04億元)"},
    {"stock_id": "2897", "stock_name": "王道銀行", "date": "2026-12-30", "category": "外資連續賣超TOP6(連16天)", "detail": "外資連16天賣超，累計-21,333張(-2.01億元)"},
    {"stock_id": "2704", "stock_name": "國賓", "date": "2026-12-30", "category": "外資連續賣超TOP7(連16天)", "detail": "外資連16天賣超，累計-513張(-0.2億元)"},
    {"stock_id": "3702", "stock_name": "大聯大", "date": "2026-12-30", "category": "外資連續賣超TOP8(連15天) / 主動型ETF減碼第2", "detail": "外資連15天賣超累計-129,043張(-114.33億元)；主動ETF減碼-1,686張(00985A大砍，持有24,306張)"},
    {"stock_id": "1904", "stock_name": "正隆", "date": "2026-12-30", "category": "外資連續賣超TOP9(連15天)", "detail": "外資連15天賣超，累計-5,864張(-1.13億元)"},
    {"stock_id": "4532", "stock_name": "瑞智", "date": "2026-12-30", "category": "外資連續賣超TOP10(連15天)", "detail": "外資連15天賣超，累計-3,471張(-0.67億元)"},

    # ================= 2026-12-30 投信連續買超 TOP 10 (排序:天數) =================
    {"stock_id": "2382", "stock_name": "廣達", "date": "2026-12-30", "category": "投信連續買超TOP1(連16天)", "detail": "投信連16天買超，累計+92,541張(+267.44億元)"},
    {"stock_id": "2451", "stock_name": "創見", "date": "2026-12-30", "category": "投信連續買超TOP2(連15天)", "detail": "投信連15天買超，累計+40,195張(+120.99億元)"},
    {"stock_id": "2606", "stock_name": "裕民", "date": "2026-12-30", "category": "投信連續買超TOP3(連15天)", "detail": "投信連15天買超，累計+11,950張(+8.48億元)"},
    {"stock_id": "2637", "stock_name": "慧洋-KY", "date": "2026-12-30", "category": "投信連續買超TOP4(連13天)", "detail": "投信連13天買超，累計+3,943張(+3.65億元)"},
    {"stock_id": "1476", "stock_name": "儒鴻", "date": "2026-12-30", "category": "投信連續買超TOP5(連13天)", "detail": "投信連13天買超，累計+2,190張(+8.2億元)"},
    {"stock_id": "2610", "stock_name": "華航", "date": "2026-12-30", "category": "投信連續買超TOP6(連12天)", "detail": "投信連12天買超，累計+49,554張(+10.48億元)"},
    {"stock_id": "2376", "stock_name": "技嘉", "date": "2026-12-30", "category": "投信連續買超TOP7(連12天)", "detail": "投信連12天買超，累計+36,955張(+95.71億元)"},
    {"stock_id": "6669", "stock_name": "緯穎", "date": "2026-12-30", "category": "投信連續買超TOP8(連11天) / 三大法人合計買超(上市金額第7) / 主動型ETF加碼第14", "detail": "投信連11天買超累計+27,667張(+456.51億元)；本日上市三大法人買超311張(+5.13億元)；主動ETF加碼+153張(19檔持有9,731張)"},
    {"stock_id": "2464", "stock_name": "盟立", "date": "2026-12-30", "category": "投信連續買超TOP9(連11天) / 主動型ETF加碼第12", "detail": "12/30續漲1.2%；投信連11天買超累計+4,741張(+9.65億元)；主動ETF加碼+170張(1檔持有500張)"},
    {"stock_id": "5536", "stock_name": "聖暉*", "date": "2026-12-30", "category": "投信連續買超TOP10(連11天)", "detail": "投信連11天買超，累計+2,159張(+16.95億元)"},

    # ================= 2026-12-30 投信連續賣超 TOP 10 (排序:天數) =================
    {"stock_id": "3665", "stock_name": "貿聯-KY", "date": "2026-12-30", "category": "投信連續賣超TOP2(連18天)", "detail": "投信連18天賣超，累計-8,164張(-98.38億元)"},
    {"stock_id": "4958", "stock_name": "臻鼎-KY", "date": "2026-12-30", "category": "投信連續賣超TOP3(連17天) / 主動型ETF減碼第6", "detail": "投信連17天賣超累計-36,500張(-98.37億元)；主動ETF減碼-177張(6檔持有2,278張)"},
    {"stock_id": "3131", "stock_name": "弘塑", "date": "2026-12-30", "category": "投信連續賣超TOP4(連17天)", "detail": "投信連17天賣超，累計-694張(-7.87億元)"},
    {"stock_id": "1303", "stock_name": "南亞", "date": "2026-12-30", "category": "投信連續賣超TOP5(連13天) / 三大法人合計買超(上市張數第4/金額第3)", "detail": "本日漲2.11%，三大法人轉買超4,953張(+9.61億元)；惟投信仍連13天賣超累計-159,153張(-308.76億元)"},
    {"stock_id": "8021", "stock_name": "尖點", "date": "2026-12-30", "category": "投信連續賣超TOP6(連13天)", "detail": "投信連13天賣超，累計-8,638張(-18.1億元)"},
    {"stock_id": "6805", "stock_name": "富世達", "date": "2026-12-30", "category": "投信連續賣超TOP7(連13天) / 三大法人合計賣超(上市金額第8) / 主動型ETF減碼第7", "detail": "投信連13天賣超累計-3,685張(-48.83億元)；本日三大法人賣超471張(-6.24億元)；主動ETF減碼-159張(持有3,849張)"},
    {"stock_id": "6510", "stock_name": "精測", "date": "2026-12-30", "category": "投信連續賣超TOP8(連13天)", "detail": "投信連13天賣超，累計-2,283張(-39.73億元)"},
    {"stock_id": "1216", "stock_name": "統一", "date": "2026-12-30", "category": "投信連續賣超TOP9(連12天)", "detail": "投信連12天賣超，累計-36,614張(-28.56億元)"},
    {"stock_id": "6715", "stock_name": "嘉基", "date": "2026-12-30", "category": "投信連續賣超TOP10(連12天) / 主動型ETF減碼第5", "detail": "投信連12天賣超累計-5,694張(-10.14億元)；主動ETF減碼-380張(持有573張)"},

    # ================= 2026-12-30 三大法人合計買賣超 TOP 10 (上市張數/金額) =================
    {"stock_id": "2609", "stock_name": "陽明", "date": "2026-12-30", "category": "三大法人合計買超(上市張數第1/金額第6)", "detail": "買超9,810張(+6.13億元)居上市張數第1"},
    {"stock_id": "2603", "stock_name": "長榮", "date": "2026-12-30", "category": "三大法人合計買超(上市張數第2/金額第2) / 主動型ETF加碼第11", "detail": "買超7,483張(+20.17億元)居上市雙亞；3檔主動ETF加碼+185張(7檔持有2,537張)"},
    {"stock_id": "2344", "stock_name": "華邦電", "date": "2026-12-30", "category": "三大法人合計買超(上市張數第3/金額第5)", "detail": "買超6,102張(+6.19億元)"},
    {"stock_id": "4938", "stock_name": "和碩", "date": "2026-12-30", "category": "三大法人合計買超(上市張數第5/金額第9) / 主動型ETF加碼第1", "detail": "三大法人買超4,480張(+4.23億元)；00985A新建3,347張帶動主動ETF加碼+3,347張居首(2檔持有17,147張)"},
    {"stock_id": "2883", "stock_name": "凱基金", "date": "2026-12-30", "category": "三大法人合計買超(上市張數第6)", "detail": "買超4,048張(+1.19億元)"},
    {"stock_id": "2337", "stock_name": "旺宏", "date": "2026-12-30", "category": "三大法人合計買超(上市張數第7)", "detail": "買超3,426張(+2.1億元)"},
    {"stock_id": "6443", "stock_name": "元晶", "date": "2026-12-30", "category": "三大法人合計買超(上市張數第9)", "detail": "買超3,154張(+0.83億元)"},
    {"stock_id": "2515", "stock_name": "中工", "date": "2026-12-30", "category": "三大法人合計買超(上市張數第10)", "detail": "買超2,887張(+0.27億元)"},
    {"stock_id": "2330", "stock_name": "台積電", "date": "2026-12-30", "category": "三大法人合計買超(上市金額第1) / 主動型ETF減碼第10", "detail": "尾盤急拉漲35元(+1.6%)貢獻大盤約278點，三大法人買超1,622張(+35.28億元)居上市金額第1；主動ETF微減-25張(24檔持有51,368張，比重282.63%)"},
    {"stock_id": "2454", "stock_name": "聯發科", "date": "2026-12-30", "category": "三大法人合計買超(上市金額第4)", "detail": "漲1.2%，三大法人買超256張(+9.53億元)"},
    {"stock_id": "6213", "stock_name": "聯茂", "date": "2026-12-30", "category": "三大法人合計買超(上市金額第8)", "detail": "買超1,172張(+5.06億元)"},
    {"stock_id": "3653", "stock_name": "健策", "date": "2026-12-30", "category": "三大法人合計買超(上市金額第10)", "detail": "買超72張(+4.02億元)"},

    {"stock_id": "2891", "stock_name": "中信金", "date": "2026-12-30", "category": "三大法人合計賣超(上市張數第1/金額第3) / 主動型ETF加碼第5", "detail": "三大法人賣超14,355張(-8.37億元)居上市張數第1；2檔主動ETF逆勢加碼+1,200張(5檔持有28,266張)"},
    {"stock_id": "2886", "stock_name": "兆豐金", "date": "2026-12-30", "category": "三大法人合計賣超(上市張數第2)", "detail": "賣超12,058張(-5.2億元)"},
    {"stock_id": "2880", "stock_name": "華南金", "date": "2026-12-30", "category": "三大法人合計賣超(上市張數第3)", "detail": "賣超8,113張(-2.92億元)"},
    {"stock_id": "2313", "stock_name": "華通", "date": "2026-12-30", "category": "三大法人合計賣超(上市張數第4/金額第1)", "detail": "三大法人賣超7,015張(-13.05億元)居上市金額第1"},
    {"stock_id": "2303", "stock_name": "聯電", "date": "2026-12-30", "category": "三大法人合計賣超(上市張數第5)", "detail": "賣超5,233張(-4.4億元)"},
    {"stock_id": "2489", "stock_name": "瑞軒", "date": "2026-12-30", "category": "三大法人合計賣超(上市張數第6)", "detail": "賣超4,320張(-1.27億元)"},
    {"stock_id": "2890", "stock_name": "永豐金", "date": "2026-12-30", "category": "三大法人合計賣超(上市張數第7)", "detail": "賣超4,300張(-1.4億元)"},
    {"stock_id": "2449", "stock_name": "京元電子", "date": "2026-12-30", "category": "三大法人合計賣超(上市張數第8/金額第5)", "detail": "賣超3,925張(-6.59億元)"},
    {"stock_id": "3231", "stock_name": "緯創", "date": "2026-12-30", "category": "三大法人合計賣超(上市張數第9/金額第10) / 主動型ETF減碼第3", "detail": "三大法人賣超3,737張(-5.59億元)；主動ETF減碼-1,500張(12檔持有15,712張)"},
    {"stock_id": "3704", "stock_name": "合勤控", "date": "2026-12-30", "category": "三大法人合計賣超(上市張數第10)", "detail": "賣超3,710張(-2.18億元)"},
    {"stock_id": "3037", "stock_name": "欣興", "date": "2026-12-30", "category": "三大法人合計賣超(上市金額第2) / 主動型ETF加碼第3(近10日淨加碼6,758張)", "detail": "續漲3.78%收631元，三大法人賣超1,571張(-9.92億元)；惟獲3檔主動ETF加碼+2,320張(00406A+2,000張拉高至7,078張、00982A新建300張、00410A+20張)，近10日淨加碼6,758張"},
    {"stock_id": "2317", "stock_name": "鴻海", "date": "2026-12-30", "category": "三大法人合計賣超(上市金額第4)", "detail": "賣超3,595張(-8.11億元)"},
    {"stock_id": "6285", "stock_name": "啟碁", "date": "2026-12-30", "category": "三大法人合計賣超(上市金額第6) / 主動型ETF加碼第15", "detail": "股價漲2.5%；三大法人賣超2,320張(-6.3億元)；主動ETF加碼+148張(10檔持有8,602張)"},
    {"stock_id": "2308", "stock_name": "台達電", "date": "2026-12-30", "category": "三大法人合計賣超(上市金額第7) / 主動型ETF加碼第17", "detail": "三大法人賣超575張(-6.27億元)；2檔主動ETF加碼+121張(17檔持有15,195張)"},
    {"stock_id": "3029", "stock_name": "零壹", "date": "2026-12-30", "category": "三大法人合計賣超(上市金額第9)", "detail": "賣超3,038張(-5.6億元)"},

    # ================= 2026-12-30 三大法人合計買賣超 TOP 10 (上櫃張數/金額) =================
    {"stock_id": "5314", "stock_name": "世紀*", "date": "2026-12-30", "category": "三大法人合計買超(上櫃張數第1)", "detail": "買超1,048張(+0.2億元)居上櫃張數第1"},
    {"stock_id": "8299", "stock_name": "群聯", "date": "2026-12-30", "category": "三大法人合計買超(上櫃張數第2/金額第1)", "detail": "記憶體族群中相對抗跌，買超1,028張(+18.55億元)居上櫃金額第1"},
    {"stock_id": "3105", "stock_name": "穩懋", "date": "2026-12-30", "category": "三大法人合計買超(上櫃張數第3/金額第2)", "detail": "收跌1.9%，三大法人逆勢買超954張(+5.4億元)"},
    {"stock_id": "3163", "stock_name": "波若威", "date": "2026-12-30", "category": "三大法人合計買超(上櫃張數第4/金額第3)", "detail": "買超852張(+3.33億元)"},
    {"stock_id": "6697", "stock_name": "東捷資訊", "date": "2026-12-30", "category": "三大法人合計買超(上櫃張數第5)", "detail": "買超689張(+0.54億元)"},
    {"stock_id": "5351", "stock_name": "鈺創", "date": "2026-12-30", "category": "三大法人合計買超(上櫃張數第6)", "detail": "買超688張(+0.58億元)"},
    {"stock_id": "1785", "stock_name": "光洋科", "date": "2026-12-30", "category": "三大法人合計買超(上櫃張數第7)", "detail": "買超623張(+0.5億元)"},
    {"stock_id": "4979", "stock_name": "華星光", "date": "2026-12-30", "category": "三大法人合計買超(上櫃張數第8/金額第7)", "detail": "買超608張(+1.91億元)"},
    {"stock_id": "6690", "stock_name": "安碁資訊", "date": "2026-12-30", "category": "三大法人合計買超(上櫃張數第9/金額第6)", "detail": "資安概念領軍漲停，買超552張(+2.26億元)"},
    {"stock_id": "6488", "stock_name": "環球晶", "date": "2026-12-30", "category": "三大法人合計買超(上櫃張數第10/金額第5) / 主動型ETF加碼第8", "detail": "收跌1.2%，三大法人買超421張(+2.41億元)；2檔主動ETF加碼+421張(持有1,110張)"},
    {"stock_id": "3081", "stock_name": "聯亞", "date": "2026-12-30", "category": "三大法人合計買超(上櫃金額第4)", "detail": "買超211張(+2.95億元)"},
    {"stock_id": "3491", "stock_name": "昇達科", "date": "2026-12-30", "category": "三大法人合計買超(上櫃金額第9)", "detail": "買超45張(+0.67億元)"},

    {"stock_id": "6182", "stock_name": "合晶", "date": "2026-12-30", "category": "三大法人合計賣超(上櫃張數第1/金額第4)", "detail": "賣超5,163張(-3.21億元)居上櫃張數第1"},
    {"stock_id": "4147", "stock_name": "中裕", "date": "2026-12-30", "category": "三大法人合計賣超(上櫃張數第2)", "detail": "賣超2,755張(-1.51億元)"},
    {"stock_id": "5490", "stock_name": "同亨", "date": "2026-12-30", "category": "三大法人合計賣超(上櫃張數第3)", "detail": "賣超2,337張(-1.33億元)"},
    {"stock_id": "1815", "stock_name": "富喬", "date": "2026-12-30", "category": "三大法人合計賣超(上櫃張數第4/金額第10)", "detail": "賣超2,331張(-2.05億元)"},
    {"stock_id": "6245", "stock_name": "立端", "date": "2026-12-30", "category": "三大法人合計賣超(上櫃張數第5/金額第6)", "detail": "高檔換手(單日成交近60億、盤中漲逾8%收平盤165.5元)，三大法人賣超1,882張(-3.11億元)"},
    {"stock_id": "6548", "stock_name": "長科*", "date": "2026-12-30", "category": "三大法人合計賣超(上櫃張數第6)", "detail": "賣超1,738張(-0.95億元)"},
    {"stock_id": "3324", "stock_name": "雙鴻", "date": "2026-12-30", "category": "三大法人合計賣超(上櫃張數第7/金額第2)", "detail": "賣超1,423張(-11.58億元)"},
    {"stock_id": "6221", "stock_name": "晉泰", "date": "2026-12-30", "category": "三大法人合計賣超(上櫃張數第8)", "detail": "賣超1,312張(-0.58億元)"},
    {"stock_id": "3260", "stock_name": "威剛", "date": "2026-12-30", "category": "三大法人合計賣超(上櫃張數第9/金額第3)", "detail": "賣超1,300張(-3.93億元)"},
    {"stock_id": "3363", "stock_name": "上詮", "date": "2026-12-30", "category": "三大法人合計賣超(上櫃張數第10/金額第5)", "detail": "賣超1,179張(-3.16億元)"},
    {"stock_id": "3529", "stock_name": "力旺", "date": "2026-12-30", "category": "三大法人合計賣超(上櫃金額第1) / 主動型ETF連6買(力道縮小)", "detail": "三大法人賣超297張(-11.84億元)居上櫃金額第1；主動ETF本日僅00996A增持8張(連6日累計+516張，力道較前兩日237/166張明顯縮小)"},
    {"stock_id": "5274", "stock_name": "信驊", "date": "2026-12-30", "category": "三大法人合計賣超(上櫃金額第7) / 主動型ETF減碼第12", "detail": "三大法人賣超30張(-2.92億元)；2檔主動ETF微減-6張(18檔持有1,132張)"},
    {"stock_id": "3147", "stock_name": "大綜", "date": "2026-12-30", "category": "三大法人合計賣超(上櫃金額第8)", "detail": "賣超649張(-2.44億元)"},
    {"stock_id": "6223", "stock_name": "旺矽", "date": "2026-12-30", "category": "三大法人合計賣超(上櫃金額第9) / 主動型ETF減碼第11", "detail": "三大法人賣超73張(-2.23億元)；2檔主動ETF微減-8張(22檔持有7,881張)"},

    # ================= 2026-12-30 主動型ETF合併持股差異(其餘上榜個股) =================
    {"stock_id": "1605", "stock_name": "華新", "date": "2026-12-30", "category": "主動型ETF加碼第2", "detail": "00985A大舉換股加碼+2,569張(1檔持有10,864張，比重1.30%)"},
    {"stock_id": "2353", "stock_name": "宏碁", "date": "2026-12-30", "category": "主動型ETF加碼第4", "detail": "00985A加碼+1,779張(1檔持有11,656張，比重1.44%)"},
    {"stock_id": "6505", "stock_name": "台塑化", "date": "2026-12-30", "category": "主動型ETF加碼第7", "detail": "主動ETF加碼+600張(2檔持有1,024張)"},
    {"stock_id": "2327", "stock_name": "國巨*", "date": "2026-12-30", "category": "主動型ETF加碼第9", "detail": "2檔主動ETF加碼+411張(8檔持有30,677張)"},
    {"stock_id": "3227", "stock_name": "原相", "date": "2026-12-30", "category": "主動型ETF新增第10", "detail": "主動ETF新增+400張(1檔持有，比重1.37%)"},
    {"stock_id": "3661", "stock_name": "世芯-KY", "date": "2026-12-30", "category": "主動型ETF加碼第13", "detail": "主動ETF加碼+160張(16檔持有1,904張，比重40.30%)"},
    {"stock_id": "3533", "stock_name": "嘉澤", "date": "2026-12-30", "category": "主動型ETF加碼第16", "detail": "主動ETF加碼+137張(7檔持有1,364張)"},
    {"stock_id": "3044", "stock_name": "健鼎", "date": "2026-12-30", "category": "主動型ETF加碼第18", "detail": "主動ETF加碼+110張(13檔持有5,230張)"},
    {"stock_id": "2383", "stock_name": "台光電", "date": "2026-12-30", "category": "主動型ETF加碼第20", "detail": "2檔主動ETF加碼+91張(23檔持有14,408張，比重116.66%)"},
    {"stock_id": "3036", "stock_name": "文曄", "date": "2026-12-30", "category": "主動型ETF減碼第1", "detail": "00985A減957張、00992A減864張，兩檔合計調節-1,821張(7檔持有8,788張)"},
    {"stock_id": "3711", "stock_name": "日月光投控", "date": "2026-12-30", "category": "主動型ETF減碼第4", "detail": "主動ETF減碼-445張(20檔持有66,692張，比重64.45%)"},
    {"stock_id": "6446", "stock_name": "藥華藥", "date": "2026-12-30", "category": "主動型ETF減碼第8", "detail": "主動ETF減碼-84張(9檔持有1,845張)"},
    {"stock_id": "6691", "stock_name": "洋基工程", "date": "2026-12-30", "category": "主動型ETF減碼第9", "detail": "主動ETF減碼-60張(3檔持有1,025張)"},
]

# 2026-12-30 電子檢測驗證服務產業報告 (7檔表列)
stocks_ind_1230 = [
    {
        "stock_id": "6146", "stock_name": "耕興", "main_industry": "半導體與設備檢測",
        "sub_industries": ["電子檢測驗證服務", "檢測驗證"],
        "theme_tags": ["電子檢測驗證服務", "近5日漲9.74%第1", "法人5日買555張第1", "貼近52週高241元", "殖利率5.42%"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶產業報告-電子檢測驗證服務", "category_mentioned": "電子檢測驗證服務"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶產業報告-1230(萬寶晚報贈品).pdf",
            "title": "大漲6.8%貼近52週高點241元！法人5日/20日買超皆居冠",
            "close_price": 236.5, "est_eps": 12.0, "est_pe": 19.7,
            "content": "耕興(6146)12/30上漲6.8%收236.50元貼近52週高點241元(近5日+9.74%表列第1、近20日+12.1%、今年+61.2%)。近5日法人買超555張(外資+484張)、近20日買超1,899張均居首。11月營收年增9.2%、累計年增9.6%；近四季本益比18.5倍、殖利率5.42%。估EPS 12.0元(P/E 19.7倍)。",
            "key_points": ["近5日+9.74%貼近52週高點241元", "法人5日買555張/20日買1,899張居冠", "估EPS 12.0元(P/E 19.7倍)"]
        }
    },
    {
        "stock_id": "6840", "stock_name": "東研信超", "main_industry": "半導體與設備檢測",
        "sub_industries": ["電子檢測驗證服務", "檢測驗證"],
        "theme_tags": ["電子檢測驗證服務", "近5日漲7.14%第2", "11月營收+12.6%"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶產業報告-電子檢測驗證服務", "category_mentioned": "電子檢測驗證服務"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶產業報告-1230(萬寶晚報贈品).pdf",
            "title": "近5日漲7.14%居表列第2！11月營收年增12.6%",
            "close_price": 63.0, "est_eps": 1.5, "est_pe": 42.0,
            "content": "東研信超(6840)12/30收63.00元，近5日上漲7.14%居表列第2；11月營收年增12.6%，近5日外資買超21張。萬寶估EPS 1.5元(P/E 42.0倍)。",
            "key_points": ["近5日+7.14%居第2，11月營收+12.6%", "估EPS 1.5元(P/E 42.0倍)"]
        }
    },
    {
        "stock_id": "3289", "stock_name": "宜特", "main_industry": "半導體與設備檢測",
        "sub_industries": ["電子檢測驗證服務", "半導體分析"],
        "theme_tags": ["電子檢測驗證服務", "半導體分析三檔", "土洋分歧(投信買217張)"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶產業報告-電子檢測驗證服務", "category_mentioned": "半導體分析"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶產業報告-1230(萬寶晚報贈品).pdf",
            "title": "11月營收月增19.5%、年增7.5%！投信5日買217張對作外資",
            "close_price": 106.5, "est_eps": 5.2, "est_pe": 20.5,
            "content": "宜特(3289)12/30收106.50元(近5日+1.43%)；11月營收月增19.5%、年增7.5%，但累計仍年減4.9%，後市觀察減幅是否收斂。籌碼土洋分歧：近5日投信買超217張、外資賣超90張。估EPS 5.2元(P/E 20.5倍)。",
            "key_points": ["11月營收月增19.5%、年增7.5%", "投信5日買217張、外資賣90張"]
        }
    },
    {
        "stock_id": "6830", "stock_name": "汎銓", "main_industry": "半導體與設備檢測",
        "sub_industries": ["電子檢測驗證服務", "半導體分析", "矽光子/CPO"],
        "theme_tags": ["11月營收創歷史新高", "CPO/矽光子檢測", "近20日成交56.4億過半"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶產業報告-電子檢測驗證服務", "category_mentioned": "半導體分析"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶產業報告-1230(萬寶晚報贈品).pdf",
            "title": "11月營收創歷史新高(+33.1%)！CPO與四大海外據點加速發酵",
            "close_price": 328.0, "est_eps": 3.0, "est_pe": 109.3,
            "content": "汎銓(6830)12/30收328.00元(近5日+1.39%、近20日-13.1%、今年+89.9%)，近20日成交56.4億元占細分類逾半最熱絡。11月營收月增8.2%、年增33.1%創單月歷史新高(前11月+27.4%同創同期高)，兩項均居表列第1。受惠AI晶片/先進封裝/矽光子與CPO檢測及美日陸台布局；近5日外資買247張。估EPS 3.0元(P/E 109.3倍，評價偏高不宜直接橫比)。",
            "key_points": ["11月營收+33.1%/累計+27.4%雙居表列第1", "近20日成交56.4億占產業過半", "估EPS 3.0元(P/E 109.3倍)"]
        }
    },
    {
        "stock_id": "2459", "stock_name": "敦吉", "main_industry": "半導體與設備檢測",
        "sub_industries": ["電子檢測驗證服務", "檢測驗證"],
        "theme_tags": ["殖利率6.98%表列最高", "P/E 12倍/P/B 1.05倍最低"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶產業報告-電子檢測驗證服務", "category_mentioned": "電子檢測驗證服務"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶產業報告-1230(萬寶晚報贈品).pdf",
            "title": "殖利率6.98%居冠、預估PE僅12倍！11月營收月增17.7%",
            "close_price": 60.0, "est_eps": 5.0, "est_pe": 12.0,
            "content": "敦吉(2459)12/30收60.00元(近5日+0.67%、近20日+9.9%)；殖利率6.98%表列最高，近四季P/E 12.5倍、P/B 1.05倍及預估P/E 12.0倍皆表列最低。11月營收月增17.7%、年增12.8%，惟近20日法人賣超489張。估EPS 5.0元。",
            "key_points": ["殖利率6.98%最高，估PE 12倍最低", "11月營收+12.8%，近20日法人賣489張"]
        }
    },
    {
        "stock_id": "3587", "stock_name": "閎康", "main_industry": "半導體與設備檢測",
        "sub_industries": ["電子檢測驗證服務", "半導體分析"],
        "theme_tags": ["電子檢測驗證服務", "半導體分析三檔", "11月營收+23.4%居次"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶產業報告-電子檢測驗證服務", "category_mentioned": "半導體分析"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶產業報告-1230(萬寶晚報贈品).pdf",
            "title": "11月營收+23.4%/累計+17.6%皆居第2，股價評價出現落差",
            "close_price": 165.0, "est_eps": 7.7, "est_pe": 21.4,
            "content": "閎康(3587)12/30收165.00元(近5日-1.49%、今年-9.2%)；11月營收月增10.1%、年增23.4%，累計年增17.6%，雙居表列第2僅次汎銓，但股價表現與營收出現落差。近四季P/E 20.0倍，萬寶估EPS 7.7元(P/E 21.4倍)。",
            "key_points": ["11月營收+23.4%/累計+17.6%表列第2", "估EPS 7.7元(P/E 21.4倍)"]
        }
    },
    {
        "stock_id": "3138", "stock_name": "耀登", "main_industry": "網通/電信與光通訊",
        "sub_industries": ["電子檢測驗證服務", "網通天線"],
        "theme_tags": ["電子檢測驗證服務", "11月營收年減5.3%"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶產業報告-電子檢測驗證服務", "category_mentioned": "電子檢測驗證服務"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶產業報告-1230(萬寶晚報贈品).pdf",
            "title": "11月營收年減5.3%表列唯一衰退，近5日跌6.58%",
            "close_price": 73.8, "est_eps": 0.1, "est_pe": 738.0,
            "content": "耀登(3138)12/30收73.80元，近5日下跌6.58%為表列唯一跌逾5%個股；11月營收年減5.3%、累計年減0.2%同為表列唯一年減。近5日外資微賣9張。估EPS 0.1元(P/E 738.0倍)。",
            "key_points": ["近5日-6.58%，11月營收唯一年減(-5.3%)"]
        }
    },
]

# 2026-12-30 萬寶晚報焦點個股 (頭版、華山論劍、自結獲利、今晚產業新聞、今晚爆個股、包打聽快報、ETF Watch、IPC附表)
stocks_1230_evening = [
    # ---- 華山論劍 / 頭版焦點 ----
    {
        "stock_id": "2330", "stock_name": "台積電", "main_industry": "半導體與設備檢測",
        "sub_industries": ["晶圓代工", "權值股"],
        "theme_tags": ["尾盤急拉護盤", "八大官股買2196億", "12/30三大法人買超上市金額第1"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-華山論劍", "category_mentioned": "華山論劍"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "尾盤急拉漲35元貢獻大盤278點！11/9以來官股狂買2,196億",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "台積電(2330)12/30早盤下探2,130元後尾盤急拉翻紅小漲35元(+1.6%)，貢獻大盤約278點(占漲幅逾9成)帶領台股重返3萬9。11/9~12/29八大官股大買2,196億元台積電卻僅漲0.2%；本日三大法人買超1,622張(+35.28億元)居上市金額第1。",
            "key_points": ["尾盤急拉貢獻大盤278點", "11/9~12/29官股大買2,196億"]
        }
    },
    {
        "stock_id": "7765", "stock_name": "中華資安", "main_industry": "綜合資訊軟體服務",
        "sub_industries": ["資安", "後量子密碼PQC"],
        "theme_tags": ["12/30資安漲停", "美國加速導入PQC"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-華山論劍", "category_mentioned": "資安"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "Google Gemini程式碼遭竊點火資安！12/30續鎖漲停",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "Google Gemini模型程式碼遭竊引發AI資安風暴，加上美國加速導入後量子密碼(PQC)，激勵中華資安(7765)12/30強勢漲停。",
            "key_points": ["資安成為盤面最強主流(+7.62%)", "12/30強勢漲停"]
        }
    },
    {
        "stock_id": "6690", "stock_name": "安碁資訊", "main_industry": "綜合資訊軟體服務",
        "sub_industries": ["資安", "後量子密碼PQC"],
        "theme_tags": ["12/30資安漲停", "上櫃三大法人買超"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-華山論劍", "category_mentioned": "資安"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "12/30資安主流齊噴漲停，三大法人買超552張(+2.26億)",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "安碁資訊(6690)受惠資安事件與PQC題材發酵，12/30強勢亮燈漲停，獲上櫃三大法人買超552張(+2.26億元)。",
            "key_points": ["12/30漲停，法人買超552張"]
        }
    },
    {
        "stock_id": "8272", "stock_name": "全景軟體", "main_industry": "綜合資訊軟體服務",
        "sub_industries": ["資安", "後量子密碼PQC"],
        "theme_tags": ["12/30資安漲停"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-華山論劍", "category_mentioned": "資安"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "12/30資安族群點火齊飆漲停",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "全景軟體(8272)12/30與中華資安、安碁資訊、精誠、敦陽科、叡揚、奧義賽博-KY創等七檔資安指標同步亮燈漲停。",
            "key_points": ["12/30七檔資安指標漲停之一"]
        }
    },
    {
        "stock_id": "6214", "stock_name": "精誠", "main_industry": "綜合資訊軟體服務",
        "sub_industries": ["資安", "系統整合"],
        "theme_tags": ["12/30資安漲停", "台灣大結盟伊藤忠跨境ICT"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-華山論劍", "category_mentioned": "資安"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "攜台灣大/伊藤忠拓展跨境ICT！12/30同步強鎖漲停",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "精誠(6214)12/30強勢漲停；母公司台灣大(3045，持股61.02%)與日本伊藤忠商事結盟，串聯四方生態系拓展日本/東協/美國跨境ICT與長線維運商機。",
            "key_points": ["12/30漲停", "受惠台灣大結盟伊藤忠生態系"]
        }
    },
    {
        "stock_id": "2480", "stock_name": "敦陽科", "main_industry": "綜合資訊軟體服務",
        "sub_industries": ["資安", "系統整合"],
        "theme_tags": ["12/30資安漲停"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-華山論劍", "category_mentioned": "資安"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "12/30資安族群點火齊飆漲停",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "敦陽科(2480)受惠AI資安事件與PQC加速導入，12/30強勢亮燈漲停。",
            "key_points": ["12/30七檔資安指標漲停之一"]
        }
    },
    {
        "stock_id": "6752", "stock_name": "叡揚", "main_industry": "綜合資訊軟體服務",
        "sub_industries": ["資安", "軟體服務"],
        "theme_tags": ["12/30資安漲停"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-華山論劍", "category_mentioned": "資安"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "12/30資安族群點火齊飆漲停",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "叡揚(6752)12/30與中華資安、安碁資訊等指標股同步亮燈漲停，領軍軟體業(+4.22%)與綜合資訊軟體服務(+7.62%)大漲。",
            "key_points": ["12/30七檔資安指標漲停之一"]
        }
    },
    {
        "stock_id": "7823", "stock_name": "奧義賽博-KY創", "main_industry": "綜合資訊軟體服務",
        "sub_industries": ["資安", "AI資安"],
        "theme_tags": ["12/30資安漲停", "11月自結EPS -0.12元"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-華山論劍", "category_mentioned": "資安"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "12/30飆漲9.7%收164元漲停！11月自結營收3,530萬、每股虧0.12元",
            "close_price": 164.0, "est_eps": None, "est_pe": None,
            "content": "奧義賽博-KY創(7823)12/30受資安題材帶動強鎖漲停(+9.7%)收164元；12/29公布11月自結營收35.3百萬元、稅後虧4百萬元、單月EPS -0.12元。",
            "key_points": ["12/30漲停收164元", "11月自結單月EPS -0.12元"]
        }
    },
    {
        "stock_id": "3443", "stock_name": "創意", "main_industry": "半導體與設備檢測",
        "sub_industries": ["ASIC/IP", "千金股"],
        "theme_tags": ["明日拚7000大關"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-華山論劍", "category_mentioned": "華山論劍"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "12/30續大漲，12/31封關日挑戰7,000元大關",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "創意(3443)繼昨日漲停後12/30再度大漲，華山論劍點出封關日有機會挑戰7,000元整數大關。",
            "key_points": ["12/30大漲，明日挑戰7,000元"]
        }
    },
    {
        "stock_id": "3529", "stock_name": "力旺", "main_industry": "半導體與設備檢測",
        "sub_industries": ["ASIC/IP", "後量子密碼PQC", "千金股"],
        "theme_tags": ["盤中衝4,150元", "主動ETF連6買516張(力道縮)"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-ETF Watch", "category_mentioned": "ETF Watch"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "攻上4,150元後震盪收3,980元，主動ETF連6買但力道明顯縮減",
            "close_price": 3980.0, "est_eps": None, "est_pe": None,
            "content": "力旺(3529)高檔震盪(p.2指衝上4,150元後拉回小跌，p.14 ETF Watch載收3,980元+4.18%)；主動ETF本日僅00996A增持8張(連6日淨增516張，近8成集中週一二)，三大法人賣超297張(-11.84億)居上櫃金額第1。",
            "key_points": ["主動ETF連6買516張但力道轉弱", "三大法人賣超11.84億居上櫃第1"]
        }
    },
    {
        "stock_id": "3037", "stock_name": "欣興", "main_industry": "PCB/MB產業",
        "sub_industries": ["ABF載板"],
        "theme_tags": ["12/30漲3.78%收631元", "主動ETF加碼2,320張(近10日+6,758張)"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-ETF Watch", "category_mentioned": "ETF Watch"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "續漲3.78%收631元！3檔主動ETF狂加2,320張(00406A連買至7,078張)",
            "close_price": 631.0, "est_eps": None, "est_pe": None,
            "content": "欣興(3037)12/30續漲3.78%收631元(強於南電跌1.5%)；3檔主動ETF合計加碼2,320張(00406A+2,000張至7,078張、00982A新建300張、00410A+20張)，近10日淨加碼6,758張扭轉前10日淨減逾萬張局面。",
            "key_points": ["續漲3.78%收631元", "主動ETF近10日淨加碼6,758張"]
        }
    },

    # ---- 自結獲利 (p.5) ----
    {
        "stock_id": "3593", "stock_name": "力銘", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["電源供應器/電子零組件"],
        "theme_tags": ["11月自結EPS -0.39元"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-11月自結獲利", "category_mentioned": "11月自結獲利"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "11月自結營收4,430萬、單月稅後虧2,400萬(EPS -0.39元)",
            "close_price": 8.11, "est_eps": None, "est_pe": None,
            "content": "力銘(3593)12/30收8.11元(-7.84%)；公布11月自結單月營收44.3百萬元、稅後虧損24百萬元、單月EPS -0.39元。",
            "key_points": ["11月自結單月EPS -0.39元"]
        }
    },
    {
        "stock_id": "3664", "stock_name": "安瑞-KY", "main_industry": "綜合資訊軟體服務",
        "sub_industries": ["資安", "雲端網路安全"],
        "theme_tags": ["11月自結由虧轉盈", "12/30漲停+9.99%"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-11月自結獲利", "category_mentioned": "11月自結獲利"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "漲停收9.14元！11月自結由虧轉盈、單月EPS 0.26元",
            "close_price": 9.14, "est_eps": None, "est_pe": None,
            "content": "安瑞-KY(3664)12/30漲停(+9.99%)收9.14元；11月自結營收28.2百萬元、稅後獲利20百萬元(去年同期虧)，單月EPS 0.26元由虧轉盈。",
            "key_points": ["漲停收9.14元，11月EPS 0.26元轉盈"]
        }
    },
    {
        "stock_id": "5353", "stock_name": "台林", "main_industry": "網通/電信與光通訊",
        "sub_industries": ["網通設備"],
        "theme_tags": ["11月自結EPS 0.27元(+29%)", "12/30漲停+10%"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-11月自結獲利", "category_mentioned": "11月自結獲利"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "漲停收40.7元！11月自結獲利年增29%、EPS 0.27元",
            "close_price": 40.7, "est_eps": None, "est_pe": None,
            "content": "台林(5353)12/30強鎖漲停(+10%)收40.7元；11月自結營收222百萬元、稅後獲利20百萬元(+29%)、單月EPS 0.27元(去年同期0.20元)。",
            "key_points": ["漲停收40.7元，11月EPS 0.27元(+29%)"]
        }
    },
    {
        "stock_id": "5388", "stock_name": "中磊", "main_industry": "網通/電信與光通訊",
        "sub_industries": ["網通設備"],
        "theme_tags": ["11月自結獲利年增87%"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-11月自結獲利", "category_mentioned": "11月自結獲利"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "11月自結營收75.29億、單月EPS 0.56元(獲利年增87%)",
            "close_price": 112.5, "est_eps": None, "est_pe": None,
            "content": "中磊(5388)12/29公布11月自結營收7,529百萬元、稅後獲利166百萬元(+87%)、單月EPS 0.56元；12/30小跌0.44%收112.5元。",
            "key_points": ["11月自結EPS 0.56元，獲利年增87%"]
        }
    },
    {
        "stock_id": "4174", "stock_name": "浩鼎", "main_industry": "生技醫療與保健",
        "sub_industries": ["新藥研發"],
        "theme_tags": ["11月自結虧損縮小", "12/30跌停-9.91%"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-11月自結獲利", "category_mentioned": "11月自結獲利"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "11月自結EPS -0.62元虧損縮小，12/30急殺跌停154.5元",
            "close_price": 154.5, "est_eps": None, "est_pe": None,
            "content": "浩鼎(4174)12/29公布11月自結營收8.6百萬元、稅後虧81.1百萬元、單月EPS -0.62元(去年同期-1.06元虧損縮小)；12/30重挫9.91%收154.5元。",
            "key_points": ["11月EPS -0.62元(虧損縮小)", "12/30重挫9.91%"]
        }
    },
    {
        "stock_id": "6588", "stock_name": "東典光電", "main_industry": "網通/電信與光通訊",
        "sub_industries": ["光通訊", "濾光片"],
        "theme_tags": ["11月自結由虧轉盈", "12/30漲停+9.98%"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-11月自結獲利", "category_mentioned": "11月自結獲利"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "漲停收99.2元！11月自結EPS 0.16元由虧轉盈",
            "close_price": 99.2, "est_eps": None, "est_pe": None,
            "content": "東典光電(6588)12/30漲停(+9.98%)收99.2元；12/29公布11月自結營收32.8百萬元、稅後獲利5百萬元、單月EPS 0.16元(去年同期0.00元)。",
            "key_points": ["漲停收99.2元，11月EPS 0.16元"]
        }
    },

    # ---- 今晚產業新聞 (p.6) ----
    {
        "stock_id": "2317", "stock_name": "鴻海", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["AI伺服器", "組裝代工"],
        "theme_tags": ["DIGITIMES估全球伺服器5年CAGR 9%", "Arm架構2031占37.8%"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚產業新聞", "category_mentioned": "AI伺服器"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "受惠亞馬遜明年採購占18.7%居冠！全球伺服器2031破2,900萬台",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "DIGITIMES估2026~2031年全球伺服器出貨CAGR 9%(2031破2,900萬台)，今年1,898萬台(+14.4%)、明年受供電與載板限制放緩至+9.6%，高階AI占比明年躍20.9%；亞馬遜採購占18.7%居冠，鴻海/廣達為龍頭受惠。",
            "key_points": ["伺服器5年CAGR 9%", "亞馬遜採購占18.7%利多鴻海/廣達"]
        }
    },
    {
        "stock_id": "2382", "stock_name": "廣達", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["AI伺服器", "組裝代工"],
        "theme_tags": ["投信連16買TOP1(9.25萬張)", "DIGITIMES AI伺服器龍頭"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚產業新聞", "category_mentioned": "AI伺服器"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "投信連16買267.44億元居冠！搭AI伺服器高階占比躍升",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "廣達(2382)獲投信連16天買超累計+92,541張(+267.44億元)居天數榜第1；DIGITIMES看好高階AI伺服器明年占比躍20.9%、鴻海與廣達為核心受惠龍頭。",
            "key_points": ["投信連16買9.25萬張", "受惠2027高階AI伺服器占比躍升"]
        }
    },
    {
        "stock_id": "4979", "stock_name": "華星光", "main_industry": "網通/電信與光通訊",
        "sub_industries": ["光通訊", "800G/1.6T光模組"],
        "theme_tags": ["陸光模組喊漲800G+10%/1.6T+25-30%", "非紅供應鏈"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚產業新聞", "category_mentioned": "光通訊"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "陸光模組傳喊漲10%-30%！非紅供應鏈迎跟漲潮、法人買608張",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "大陸光通訊模組廠傳喊漲(800G漲逾一成、1.6T上看25%-30%)，主因PCB/DSP等零組件漲價；北美雲端重視非紅供應鏈，華星光/波若威/眾達-KY/前鼎可望受惠跟漲。本日三大法人買超608張(+1.91億)。",
            "key_points": ["陸光模組喊漲激勵非紅供應鏈", "三大法人買超608張"]
        }
    },
    {
        "stock_id": "3163", "stock_name": "波若威", "main_industry": "網通/電信與光通訊",
        "sub_industries": ["光通訊", "CPO/矽光子"],
        "theme_tags": ["光模組喊漲非紅受惠", "上櫃三大法人買超第4/金額第3"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚產業新聞", "category_mentioned": "光通訊"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "非紅光通訊跟漲受惠！12/30上櫃法人買超852張(+3.33億)",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "波若威(3163)列北美雲端非紅光通訊供應鏈受惠指標，可望受惠800G/1.6T模組漲價潮，12/30三大法人買超852張(+3.33億元)。",
            "key_points": ["非紅光通訊模組受惠股", "三大法人買超852張"]
        }
    },
    {
        "stock_id": "4977", "stock_name": "眾達-KY", "main_industry": "網通/電信與光通訊",
        "sub_industries": ["光通訊", "800G/1.6T光模組"],
        "theme_tags": ["非紅光通訊模組跟漲受惠"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚產業新聞", "category_mentioned": "光通訊"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "陸800G/1.6T光模組喊漲，強化模組端有望跟漲",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "眾達-KY(4977)與華星光、波若威、前鼎並列非紅光通訊模組端指標，有望受惠北美雲端轉單與漲價潮推升明年業績。",
            "key_points": ["受惠非紅供應鏈與模組漲價"]
        }
    },
    {
        "stock_id": "4908", "stock_name": "前鼎", "main_industry": "網通/電信與光通訊",
        "sub_industries": ["光通訊", "光收發模組"],
        "theme_tags": ["非紅光通訊模組跟漲受惠"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚產業新聞", "category_mentioned": "光通訊"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "強化模組端搭上陸廠漲價潮，受惠非紅光通訊轉單",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "前鼎(4908)列為強化模組端非紅供應鏈代表，受惠800G/1.6T模組漲價預期(惟業界提醒現多屬通路現貨急單)。",
            "key_points": ["非紅光通訊模組跟漲概念"]
        }
    },
    {
        "stock_id": "6526", "stock_name": "達發", "main_industry": "半導體與設備檢測",
        "sub_industries": ["IC設計", "光通訊DSP"],
        "theme_tags": ["50G PAM4 DSP已量產", "100G明年H1放量", "聯發科集團"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚產業新聞", "category_mentioned": "IC設計"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "光通訊DSP吃緊搶單！50G已量產、100G明年H1放量、200G定案",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "邁威爾/博通主導的光通訊DSP供應吃緊，聯發科旗下達發(6526)卡位搶單：單通道50G PAM4 DSP已量產，100G已Q3出貨明年H1放量，200G目標明年底定案，明年光通訊營收拚延續數倍成長。",
            "key_points": ["光通訊DSP搶單，100G明年H1放量", "明年光通訊營收拚數倍成長"]
        }
    },
    {
        "stock_id": "2379", "stock_name": "瑞昱", "main_industry": "半導體與設備檢測",
        "sub_industries": ["IC設計", "光通訊DSP"],
        "theme_tags": ["明年H2推400G/800G PAM4 DSP", "外資連13買251.1億"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚產業新聞", "category_mentioned": "IC設計"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "明年H2推400G/800G PAM4 DSP！外資連13買達251.1億元",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "受惠光通訊DSP供應吃緊，瑞昱(2379)將於明年下半年推出400G及800G PAM4 DSP解決方案。籌碼面外資已連13買累計+27,383張(+251.1億元)，主動ETF亦加碼+100張。",
            "key_points": ["明年H2推400G/800G PAM4 DSP", "外資連13買251.1億元"]
        }
    },

    # ---- 今晚爆個股 (p.7-10) ----
    {
        "stock_id": "8050", "stock_name": "廣積", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "AI邊緣運算"],
        "theme_tags": ["11月EPS 0.27元(+286.1%)", "訂單能見度看到2028年", "網通網安占比55%"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "11月營收8億(+235.3%)/EPS 0.27元！訂單看到2028年",
            "close_price": 78.0, "est_eps": 4.8, "est_pe": 16.0,
            "content": "廣積(8050)12/30微跌0.64%收78元(量18,332張)；公布11月自結營收8億元(+235.3%)、稅後純益4,060萬(+286.1%)、單月EPS 0.27元(去年同期-0.15元由虧轉盈)。美系網安客戶拉貨推升下半年網通網安占比55%創新高，訂單能見度看到2028年；明年4月展示PQC解決方案。前11月營收73.24億(+49.4%)創新高。",
            "key_points": ["11月EPS 0.27元(+286.1%)", "網通網安占55%，訂單看到2028年", "估EPS 4.8元(P/E 16倍)"]
        }
    },
    {
        "stock_id": "3045", "stock_name": "台灣大", "main_industry": "網通/電信與光通訊",
        "sub_industries": ["電信服務", "跨境ICT"],
        "theme_tags": ["結盟日本伊藤忠商事", "攜精誠拓日本/東協/美國ICT"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "結盟日本伊藤忠商事，攜精誠拓展日本/東協/美國跨境ICT",
            "close_price": 129.0, "est_eps": 5.5, "est_pe": 23.0,
            "content": "台灣大(3045)12/30漲2.38%收129元；與日本伊藤忠商事簽署策略結盟MOU，串聯台灣大、精誠(持股61.02%)、伊藤忠及伊藤忠科技四方生態系，提供網路布建、IT整合與長線維運跨境ICT服務。估EPS 5.5元(P/E 23倍)。",
            "key_points": ["結盟伊藤忠，攜精誠拓跨境ICT", "估EPS 5.5元(P/E 23倍)"]
        }
    },
    {
        "stock_id": "2356", "stock_name": "英業達", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["AI伺服器", "組裝代工"],
        "theme_tags": ["追加2.2億美元裝修休士頓廠", "BIS影響<5%"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "半年二度加碼休士頓廠(2.2億美元)！明年業績估高雙位數成長",
            "close_price": 41.05, "est_eps": 3.3, "est_pe": 12.0,
            "content": "英業達(2356)12/30跌1.08%收41.05元；董事會通過追加2.2億美元裝修美國德州休士頓廠並增資北美子公司6,000萬美元(半年內二度加碼)。BIS擴大管制東協四國及巴西暫停出貨影響不到5%，新一代GPU/ASIC獲多項設計導入，明年估高雙位數成長。估EPS 3.3元(P/E 12倍)。",
            "key_points": ["追加2.2億美元擴德州休士頓廠", "估EPS 3.3元(P/E 12倍)"]
        }
    },
    {
        "stock_id": "2233", "stock_name": "宇隆", "main_industry": "汽車與車用零組件",
        "sub_industries": ["人形機器人減速機", "汽車零件"],
        "theme_tags": ["人形機器人減速機轉入接單", "投資5億年產能逾10萬顆"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "人形機器人減速機轉入實質接單！明年業績拚倍數成長",
            "close_price": 113.0, "est_eps": 5.0, "est_pe": 23.0,
            "content": "宇隆(2233)12/30跌6.61%收113元；法說指人形機器人減速機已由送樣轉入實質接單，取得明年H1大型關節減速機訂單並啟動出貨，明年業績估倍增、2028放量。已通過台灣廠5億資本支出擴至年產10萬顆以上。估EPS 5元(P/E 23倍)。",
            "key_points": ["減速機明年H1出貨估倍數成長", "台灣廠投5億擴產至10萬顆"]
        }
    },
    {
        "stock_id": "6865", "stock_name": "偉康科技", "main_industry": "綜合資訊軟體服務",
        "sub_industries": ["資安", "FIDO身分識別"],
        "theme_tags": ["銀行明年Q1底淘汰簡訊OTP", "12/30漲停+9.94%"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "漲停收69.7元！金管會淘汰簡訊OTP引爆FIDO無密碼驗證商機",
            "close_price": 69.7, "est_eps": -2.5, "est_pe": None,
            "content": "偉康科技(6865)12/30漲停(+9.94%)收69.7元；11月自結淨損669萬、單月EPS -0.43元(Q3 -0.52元)。金管會規劃明年Q1底前淘汰網銀/行動銀行非約定轉帳簡訊OTP驗證，自主研發FIDO無密碼認證平台獲多家金融機構導入。",
            "key_points": ["漲停收69.7元，搭FIDO金融轉換潮", "11月自結EPS -0.43元，估EPS -2.5元"]
        }
    },
    {
        "stock_id": "2634", "stock_name": "漢翔", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["航太", "氫能儲能"],
        "theme_tags": ["攜氫谷動能切入氫巴", "9MW/54MWh電力島"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "攜氫谷動能切入氫能巴士國產化！航太複材延伸綠能交通",
            "close_price": 56.1, "est_eps": 2.6, "est_pe": 22.0,
            "content": "漢翔(2634)12/30漲0.18%收56.1元；與氫谷動能簽署氫巴國產化MOU，以航太先進複材切入輕量化車體並探討燃料電池與儲氫合作；10月已啟用9MW/54MWh電力島、興達混氫統包按進度推進。估EPS 2.6元(P/E 22倍)。",
            "key_points": ["切入氫巴國產化與燃料電池整合", "估EPS 2.6元(P/E 22倍)"]
        }
    },
    {
        "stock_id": "8028", "stock_name": "昇陽半導體", "main_industry": "半導體與設備檢測",
        "sub_industries": ["再生晶圓", "晶圓薄化"],
        "theme_tags": ["明年資本支出20.95億元", "2nm每片需3.15片再生晶圓"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "明年資本支出20.95億！再生晶圓月產能衝150萬片、市占拚38%",
            "close_price": 136.0, "est_eps": 7.2, "est_pe": 19.0,
            "content": "昇陽半導體(8028)12/30收平盤136元；董事會通過明年資本支出20.95億購置設備，台中港FAB3B廠完整建置月產能至少60萬片(明年底投片)。法人估明年總月產能達150萬片(2028年180萬片)，市占衝38%；2nm每片需3.15片再生晶圓。估EPS 7.2元(P/E 19倍)。",
            "key_points": ["明年資本支出20.95億擴再生晶圓", "估EPS 7.2元(P/E 19倍)"]
        }
    },
    {
        "stock_id": "7777", "stock_name": "能率亞洲", "main_industry": "金融保險產業",
        "sub_industries": ["創投", "智慧醫療/人形機器人投資"],
        "theme_tags": ["慧誠智醫2027 Q1登興櫃", "Agility Robotics獲3億美元訂單"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "主導投資慧誠智醫明年Q1登興櫃！Agility Robotics CES展新品",
            "close_price": 31.45, "est_eps": 0.6, "est_pe": 52.0,
            "content": "能率亞洲(7777)12/30跌2.48%收31.45元；主導投資智慧醫療廠慧誠智醫(北榮10台AMR回收成功率98.2%)預計明年Q1登興櫃；另轉投資Agility Robotics獲逾3億美元多年期訂單，將於CES 2027展出Digit 5。估EPS 0.6元(P/E 52倍)。",
            "key_points": ["慧誠智醫2027Q1登興櫃", "轉投資Agility獲逾3億美元訂單"]
        }
    },
    {
        "stock_id": "5288", "stock_name": "豐祥-KY", "main_industry": "汽車與車用零組件",
        "sub_industries": ["低軌衛星", "太空端機構件"],
        "theme_tags": ["12/30大漲8.65%", "低軌衛星太空端明年Q1底量產"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "飆8.65%收213.5元！跨足低軌衛星太空端機構件、明年Q1底量產",
            "close_price": 213.5, "est_eps": 16.0, "est_pe": 13.0,
            "content": "豐祥-KY(5288)12/30大漲8.65%收213.5元；繼地面接收端已出貨後，太空端衛星機構件外殼明年Q1底量產，電子營收占比拚8%-10%。11月營收9.13億(+66.27%)、前11月+40.71%；越南機櫃焊接明年Q2底建置(年產約5萬櫃)。估EPS 16元(P/E 13倍)。",
            "key_points": ["低軌衛星太空端明年Q1底量產", "11月營收+66.27%，估EPS 16元(P/E 13倍)"]
        }
    },
    {
        "stock_id": "3323", "stock_name": "加百裕", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["無人機電池", "BBU"],
        "theme_tags": ["無人機電池明年占比23.23%", "BBU明年Q4量產"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "無人機+BBU挹注，明年營收拚增15%、毛利率升至14%-15%",
            "close_price": 22.6, "est_eps": -2.0, "est_pe": None,
            "content": "加百裕(3323)12/30跌2.38%收22.6元；降筆電比重轉攻無人機(今年估3億、明年占比23.23%)與BBU(明年H1認證/Q4量產，與系統電互補合作)，拚明年營收+15%、毛利率14%-15%。前三季EPS -1.45元，估EPS -2元。",
            "key_points": ["無人機明年占比升至23.23%", "BBU明年Q4量產，與系統電互補"]
        }
    },
    {
        "stock_id": "3339", "stock_name": "泰谷", "main_industry": "網通/電信與光通訊",
        "sub_industries": ["光通訊", "800G雷射晶粒"],
        "theme_tags": ["70mW CW-LD試產", "鎖定800G明年Q2量產"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "70mW CW-LD進入試產！鎖定AI 800G模組明年Q2量產",
            "close_price": None, "est_eps": -6.0, "est_pe": None,
            "content": "泰谷(3339)70mW連續波雷射二極體晶粒進入試產，鎖定AI資料中心800G光收發模組預計明年Q2量產；發5億CB購設備，現增案明年4/13前完成募集。Q3營收2.01億，毛利率-1.1%(較Q2 -6.7%改善)。估EPS -6元。",
            "key_points": ["800G光通訊雷射晶粒試產中", "預計明年Q2量產"]
        }
    },
    {
        "stock_id": "6284", "stock_name": "佳邦", "main_industry": "被動元件產業",
        "sub_industries": ["電感/天線", "低軌衛星", "HBM應用"],
        "theme_tags": ["天線產能近滿載", "AI+低軌衛星明年倍增"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "天線產能近滿載、突破HBM技術！明年AI與低軌衛星業績倍增",
            "close_price": None, "est_eps": 2.2, "est_pe": 26.0,
            "content": "佳邦(6284)看好明年AI伺服器/記憶體/低軌衛星/車用與無人載具四大應用，AI與低軌衛星目標明年倍增；已取得HBM相關技術突破，低軌衛星布局電感與地面站天線(產能近滿載、元件約8成)。估EPS 2.2元(P/E 26倍)。",
            "key_points": ["天線產能近滿載，HBM技術突破", "估EPS 2.2元(P/E 26倍)"]
        }
    },
    {
        "stock_id": "1711", "stock_name": "永光", "main_industry": "傳產製造、營建航運與利基消費",
        "sub_industries": ["特用化學", "電子化學品"],
        "theme_tags": ["前11月稅前EPS 0.48元轉盈", "17億現增到位擴產"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "11月營收+29%、前11月稅前轉盈0.48元！17億現增擴產電化品",
            "close_price": None, "est_eps": 0.5, "est_pe": 60.0,
            "content": "永光(1711)11月自結營收7.59億(+29%)、稅前891萬(+49.7%)，前11月79.74億(+15%)、稅前EPS 0.48元轉盈。17億現增到位用於擴建電子化學品產線與冷藏冷凍倉庫(股權稀釋約9%)。估EPS 0.5元(P/E 60倍)。",
            "key_points": ["前11月稅前EPS 0.48元轉盈", "17億現增擴電子化學品產線"]
        }
    },
    {
        "stock_id": "6192", "stock_name": "巨路", "main_industry": "半導體與設備檢測",
        "sub_industries": ["程控工程", "工業控制AI"],
        "theme_tags": ["在手訂單創新高", "合作Emerson工控AI"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "在手訂單創高！半導體占4成，估EPS 10元/PE僅10倍",
            "close_price": None, "est_eps": 10.0, "est_pe": 10.0,
            "content": "巨路(6192)法說指在手訂單創新高，明年新接單與營收看優於過去幾年；前11月營收73.75億(+11.9%)、前三季EPS 7.65元。半導體占約4成，多家龍頭採用其與Emerson合作之工控AI方案。估EPS 10元(P/E 10倍)。",
            "key_points": ["在手訂單創高，半導體占4成", "估EPS 10元(P/E 10倍)"]
        }
    },
    {
        "stock_id": "6590", "stock_name": "普鴻", "main_industry": "綜合資訊軟體服務",
        "sub_industries": ["資安", "後量子密碼PQC"],
        "theme_tags": ["國內唯一獲NIST PQC演算法驗證"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "國內唯一取得美國NIST PQC驗證！明年Q2起經常性授權發酵",
            "close_price": None, "est_eps": 5.1, "est_pe": 45.0,
            "content": "普鴻(6590)10月通過美國NIST密碼演算法驗證，為國內唯一取得PQC驗證軟體公司，客戶由金融擴至政府/醫療/大企業並改採經銷+經常性授權模式，目標台灣市占1成，預期明年Q2起業績發酵。估EPS 5.1元(P/E 45倍)。",
            "key_points": ["國內唯一獲NIST PQC演算法驗證", "估EPS 5.1元(P/E 45倍)"]
        }
    },
    {
        "stock_id": "7711", "stock_name": "永擎", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["AI伺服器", "主機板/整機櫃"],
        "theme_tags": ["前11月營收358.4億創高", "Vera Rubin明年H1量產", "估PE僅7倍"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "前11月營收358.4億創高！明年拚高雙位數成長、PE僅7倍",
            "close_price": None, "est_eps": 51.0, "est_pe": 7.0,
            "content": "永擎(7711)受BIS新規及輝達合規審查影響致部分出貨遞延，年底前GB300整機櫃小量出貨，Vera Rubin明年H1量產；法人看明年仍拚高雙位數成長。前11月營收358.4億創高、前三季EPS 37.27元。估EPS 51元(P/E 7倍)。",
            "key_points": ["前三季EPS 37.27元，估51元(PE 7倍)", "Vera Rubin明年H1量產"]
        }
    },
    {
        "stock_id": "4175", "stock_name": "杏一", "main_industry": "生技醫療與保健",
        "sub_industries": ["醫療通路", "連鎖藥局"],
        "theme_tags": ["329家門市/31商場", "累積425萬會員/長照3.0"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "藥局洗牌未見底不盲目展店，聚焦獲利品質與425萬會員經營",
            "close_price": None, "est_eps": 3.8, "est_pe": 13.0,
            "content": "杏一(4175)法說指藥局過度競爭洗牌難判尾聲，集團329家門市/31商場(今年增3商場近5年最大)，明年聚焦會員力(425萬)/商品力/數位力並掌握長照3.0商機。估EPS 3.8元(P/E 13倍)。",
            "key_points": ["不盲目展店聚焦獲利與425萬會員", "估EPS 3.8元(P/E 13倍)"]
        }
    },
    {
        "stock_id": "8424", "stock_name": "紅木-KY", "main_industry": "傳產製造、營建航運與利基消費",
        "sub_industries": ["精品裝潢", "私有化下櫃"],
        "theme_tags": ["股臨會通過私有化", "明年3/15終止上櫃"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-包打聽快報", "category_mentioned": "包打聽快報"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "股臨會通過反向三角合併私有化，暫定2027/3/15終止上櫃",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "國際精品(寶格麗/Tiffany)裝潢廠紅木-KY(8424)股臨會通過與母集團STARLITE CAPITAL反向三角合併，暫定2027/3/15終止上櫃。前三季稅後虧160萬(EPS -0.03元)、前11月營收22.88億(-4.54%)。",
            "key_points": ["暫定2027/3/15私有化終止上櫃"]
        }
    },

    # ---- IPC概念股附表 (p.4, 補充重點數值) ----
    {
        "stock_id": "6579", "stock_name": "研揚", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "AI邊緣運算"],
        "theme_tags": ["外資連21買TOP1", "累計營收+30.5%"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-IPC概念股表", "category_mentioned": "AI邊緣運算"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "外資連21買居冠！12/30收170.5元、估EPS 12元(PE 14倍)",
            "close_price": 170.5, "est_eps": 12.0, "est_pe": 14.0,
            "content": "研揚(6579)列IPC AI邊緣運算代表，12/30收170.5元，前11月累計營收年增30.5%，萬寶估2026 EPS 12元(P/E 14倍)。外資連續買超21天(+2,298張/+3.92億)居天數榜第1。",
            "key_points": ["外資連21買TOP1", "估EPS 12元(P/E 14倍)"]
        }
    },
    {
        "stock_id": "6922", "stock_name": "宸曜", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "強固型與車載物流"],
        "theme_tags": ["累計營收+54.8%", "強固型電腦"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-IPC概念股表", "category_mentioned": "強固型、車載物流"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "前11月累計營收+54.8%居次！估2026 EPS 15元(PE 16倍)",
            "close_price": 237.5, "est_eps": 15.0, "est_pe": 16.0,
            "content": "宸曜(6922)12/30收237.5元，前11月累計營收年增54.8%僅次研華，萬寶估2026 EPS 15元(P/E 16倍)。",
            "key_points": ["累計+54.8%，估EPS 15元(PE 16倍)"]
        }
    },
    {
        "stock_id": "3416", "stock_name": "融程電", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "強固型與車載物流"],
        "theme_tags": ["累計營收+30.6%"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-IPC概念股表", "category_mentioned": "強固型、車載物流"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "IPC強固型代表，12/30收146元、估EPS 10元(PE 15倍)",
            "close_price": 146.0, "est_eps": 10.0, "est_pe": 15.0,
            "content": "融程電(3416)12/30收146元，前11月累計營收年增30.6%，估2026 EPS 10元(P/E 15倍)。",
            "key_points": ["累計+30.6%，估EPS 10元(PE 15倍)"]
        }
    },
    {
        "stock_id": "6570", "stock_name": "維田", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "強固型與車載物流"],
        "theme_tags": ["累計營收+27.7%"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-IPC概念股表", "category_mentioned": "強固型、車載物流"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "12/30收46.3元，累計+27.7%、估EPS 3.3元(PE 14倍)",
            "close_price": 46.3, "est_eps": 3.3, "est_pe": 14.0,
            "content": "維田(6570)12/30收46.3元，前11月累計營收+27.7%，估2026 EPS 3.3元(P/E 14倍)。",
            "key_points": ["估EPS 3.3元(P/E 14倍)"]
        }
    },
    {
        "stock_id": "3088", "stock_name": "艾訊", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "智慧工廠、自動化"],
        "theme_tags": ["累計營收+48.3%"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-IPC概念股表", "category_mentioned": "智慧工廠、自動化"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "累計營收+48.3%，12/30收122元、估EPS 9元(PE 14倍)",
            "close_price": 122.0, "est_eps": 9.0, "est_pe": 14.0,
            "content": "艾訊(3088)12/30收122元，前11月累計營收+48.3%，估2026 EPS 9元(P/E 14倍)。",
            "key_points": ["累計+48.3%，估EPS 9元(PE 14倍)"]
        }
    },
    {
        "stock_id": "6569", "stock_name": "醫揚", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "智慧醫療"],
        "theme_tags": ["智慧醫療IPC"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-IPC概念股表", "category_mentioned": "智慧醫療"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "12/30收75.1元，估2026 EPS 4元(PE 19倍)",
            "close_price": 75.1, "est_eps": 4.0, "est_pe": 19.0,
            "content": "醫揚(6569)12/30收75.1元，前11月累計營收+8.3%，估2026 EPS 4元(P/E 19倍)。",
            "key_points": ["估EPS 4元(P/E 19倍)"]
        }
    },
    {
        "stock_id": "3479", "stock_name": "安勤", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "智慧醫療"],
        "theme_tags": ["智慧醫療IPC"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-IPC概念股表", "category_mentioned": "智慧醫療"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "12/30收113.5元，估2026 EPS 8元(PE 14倍)",
            "close_price": 113.5, "est_eps": 8.0, "est_pe": 14.0,
            "content": "安勤(3479)12/30收113.5元，前11月累計營收+19.4%，估2026 EPS 8元(P/E 14倍)。",
            "key_points": ["估EPS 8元(P/E 14倍)"]
        }
    },
    {
        "stock_id": "4153", "stock_name": "鈺緯", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "智慧醫療"],
        "theme_tags": ["智慧醫療IPC"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-IPC概念股表", "category_mentioned": "智慧醫療"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "12/30收35.85元，估2026 EPS 1.7元(PE 21倍)",
            "close_price": 35.85, "est_eps": 1.7, "est_pe": 21.0,
            "content": "鈺緯(4153)12/30收35.85元，前11月累計營收+17.2%，估2026 EPS 1.7元(P/E 21倍)。",
            "key_points": ["估EPS 1.7元(P/E 21倍)"]
        }
    },
    {
        "stock_id": "3564", "stock_name": "其陽", "main_industry": "網通/電信與光通訊",
        "sub_industries": ["IPC工業電腦", "資安"],
        "theme_tags": ["IPC資安硬體"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-IPC概念股表", "category_mentioned": "資安"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "12/30收62.8元，累計營收+30.0%、估EPS 1元(PE 63倍)",
            "close_price": 62.8, "est_eps": 1.0, "est_pe": 63.0,
            "content": "其陽(3564)列IPC資安硬體概念，12/30收62.8元，前11月累計營收+30.0%，估2026 EPS 1元(P/E 63倍)。",
            "key_points": ["IPC資安硬體，累計+30.0%"]
        }
    },
    {
        "stock_id": "5258", "stock_name": "虹堡", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "零售設備與博弈"],
        "theme_tags": ["零售POS"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-IPC概念股表", "category_mentioned": "零售設備、博弈"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "12/30收58.5元，估2026 EPS 3元(PE 20倍)",
            "close_price": 58.5, "est_eps": 3.0, "est_pe": 20.0,
            "content": "虹堡(5258)12/30收58.5元，前11月累計營收+13.4%，估2026 EPS 3元(P/E 20倍)。",
            "key_points": ["估EPS 3元(P/E 20倍)"]
        }
    },
    {
        "stock_id": "8076", "stock_name": "伍豐", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "零售設備與博弈"],
        "theme_tags": ["零售博弈POS", "累計營收+33.8%"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-IPC概念股表", "category_mentioned": "零售設備、博弈"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "12/30收20.2元，累計+33.8%、估EPS 0.7元(PE 29倍)",
            "close_price": 20.2, "est_eps": 0.7, "est_pe": 29.0,
            "content": "伍豐(8076)12/30收20.2元，前11月累計營收+33.8%，估2026 EPS 0.7元(P/E 29倍)。",
            "key_points": ["累計+33.8%，估EPS 0.7元"]
        }
    },
    {
        "stock_id": "6206", "stock_name": "飛捷", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "零售設備與博弈"],
        "theme_tags": ["低本益比12倍", "累計營收+30.7%"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-IPC概念股表", "category_mentioned": "零售設備、博弈"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "12/30收130元，累計+30.7%、估EPS 11元(PE僅12倍)",
            "close_price": 130.0, "est_eps": 11.0, "est_pe": 12.0,
            "content": "飛捷(6206)12/30收130元，前11月累計營收+30.7%，估2026 EPS 11元(P/E 12倍，IPC表最低)。",
            "key_points": ["估EPS 11元(PE 12倍)"]
        }
    },
    {
        "stock_id": "8114", "stock_name": "振樺電", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "零售設備與博弈"],
        "theme_tags": ["低本益比12倍"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-IPC概念股表", "category_mentioned": "零售設備、博弈"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "12/30收171.5元，估2026 EPS 14元(PE僅12倍)",
            "close_price": 171.5, "est_eps": 14.0, "est_pe": 12.0,
            "content": "振樺電(8114)12/30收171.5元，前11月累計營收-2.5%，估2026 EPS 14元(P/E 12倍)。",
            "key_points": ["估EPS 14元(PE 12倍)"]
        }
    },
    {
        "stock_id": "6416", "stock_name": "瑞祺電通", "main_industry": "網通/電信與光通訊",
        "sub_industries": ["IPC工業電腦", "資安"],
        "theme_tags": ["12/30收漲5.8%達220.5元", "早盤亮燈漲停"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-IPC概念股表", "category_mentioned": "資安"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "早盤亮燈漲停終場+5.8%收220.5元，IPC資安最強指標",
            "close_price": 220.5, "est_eps": 7.4, "est_pe": 30.0,
            "content": "瑞祺電通(6416)12/30早盤強攻漲停，終場漲幅收斂至+5.8%收220.5元(前11月+39.7%)，估2026 EPS 7.4元(P/E 30倍)。",
            "key_points": ["漲5.8%收220.5元，早盤亮燈漲停"]
        }
    },
    {
        "stock_id": "2395", "stock_name": "研華", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "智慧場域與系統整合"],
        "theme_tags": ["累計+57.1%IPC表第1", "近高點853元"],
        "classification_entry": {"date": "2026-12-30", "source": "萬寶晚報-IPC概念股表", "category_mentioned": "智慧場域、系統整合"},
        "analysis_entry": {
            "date": "2026-12-30", "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
            "title": "IPC龍頭小跌0.7%收805元，仍貼近12/21高點853元",
            "close_price": 805.0, "est_eps": 24.0, "est_pe": 34.0,
            "content": "研華(2395)12/30小跌0.7%收805元，前11月累計+57.1%居IPC附表第1，估2026 EPS 24元(P/E 34倍)。",
            "key_points": ["IPC表累計+57.1%第1", "估EPS 24元(PE 34倍)"]
        }
    },
]

# 組合 batch_37_1230.json
batch_data = {
    "batch_id": "batch_37_1230",
    "created_at": datetime.now().astimezone().isoformat(timespec="seconds"),
    "processed_files": {
        "reports/12月份/萬寶產業報告-1230(萬寶晚報贈品).pdf": {
            "report_date": "2026-12-30",
            "report_type": "萬寶產業報告",
            "main_topic": "電子檢測驗證服務產業報告：耕興五日漲近一成，成交值占比升溫居冠",
            "extracted_stocks_count": len(stocks_ind_1230)
        },
        "reports/12月份/萬寶晚報-12_30.pdf": {
            "report_date": "2026-12-30",
            "report_type": "萬寶晚報",
            "main_topic": "資安點火、IPC換手，拉尾盤上3萬9！加權漲301點收39,076點(量縮4,584億)，七檔資安股漲停、台積電尾盤急拉貢獻278點",
            "extracted_stocks_count": len(stocks_1230_evening)
        }
    },
    "industries_updates": [
        {
            "main_industry": "半導體與設備檢測",
            "wanbao_70_sector": "電子檢測驗證服務 (7檔, 12/30 +3.2%, 11.1億, 成交占比升溫第1) / 半導體產業 (+1.02%, 2,775億) / IC設計 (+0.91%) / 設備儀器 (-0.86%)",
            "sub_categories": {
                "電子檢測驗證服務": {
                    "description": "7檔(12/30報告)：當日大漲3.2%(加權+0.8%/櫃買-0.3%)，成交值11.1億占大盤0.18%(近20日均值0.06%之3倍)升溫幅度居萬寶70大第1；近5日+3.2%(第7)、今年+38.5%。三大法人近5日買732張(外資+535/投信+190)、近20日買1,799張(外資+1,790)；11月營收合計22.5億(月增11.1%/年增13.3%/累計+9.4%)，7檔月增全數為正",
                    "stocks": [
                        {"id": "6146", "name": "耕興", "role": "近5日+9.74%第1/法人買555張最多/殖利率5.42%"},
                        {"id": "6840", "name": "東研信超", "role": "近5日+7.14%第2/11月+12.6%"},
                        {"id": "3289", "name": "宜特", "role": "半導體分析，投信5日買217張/外資賣90張"},
                        {"id": "6830", "name": "汎銓", "role": "半導體分析/CPO，11月+33.1%創高/成交56.4億過半"},
                        {"id": "2459", "name": "敦吉", "role": "殖利率6.98%最高/估PE 12倍最低"},
                        {"id": "3587", "name": "閎康", "role": "半導體分析，11月+23.4%居次"},
                        {"id": "3138", "name": "耀登", "role": "唯一11月年減(-5.3%)"}
                    ],
                    "mentioned_unlisted_or_peers": []
                }
            },
            "report_entry": {
                "date": "2026-12-30",
                "source_file": "reports/12月份/萬寶產業報告-1230(萬寶晚報贈品).pdf",
                "headline": "電子檢測驗證成交占比倍增居冠(+3.2%)！耕興貼新高、汎銓11月創歷史高",
                "summary": "7檔電子檢測驗證股成交值占大盤達0.18%(近20日3倍)升溫第1，近5日法人買732張。耕興近5日+9.74%貼近241元高點；汎銓11月+33.1%創新高受惠CPO；閎康+23.4%居次；昇陽半導體明年投20.95億擴再生晶圓；達發/瑞昱搶攻光通訊DSP。"
            }
        },
        {
            "main_industry": "綜合資訊軟體服務",
            "wanbao_70_sector": "綜合資訊軟體服務 (49檔, 12/30 +7.62%, 212億) / 軟體業 (67檔, +4.22%, 281億)",
            "report_entry": {
                "date": "2026-12-30",
                "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
                "headline": "Google Gemini程式碼遭竊點火！7檔資安股漲停、類股狂飆7.62%",
                "summary": "受AI資安風暴與美國加速導入後量子密碼(PQC)帶動，中華資安/安碁資訊/全景軟體/精誠/敦陽科/叡揚/奧義賽博-KY創七檔同步漲停；安瑞-KY自結轉盈漲停、偉康科技受惠銀行Q1底淘汰簡訊OTP轉FIDO漲停；普鴻為國內唯一取得NIST PQC驗證。"
            }
        },
        {
            "main_industry": "AI伺服器硬體、機構件與周邊",
            "wanbao_70_sector": "IPC工業電腦 (34檔, 12/30 -2.6%, 236億) / 其他組裝代工 (-1.19%) / 電子零組件 (-1.1%)",
            "sub_categories": {
                "IPC工業電腦": {
                    "description": "12/30晚報23檔細分類附表：AI邊緣運算(研揚/廣積)、強固型車載物流(維田/神基/融程電/宸曜)、智慧工廠自動化(新漢/友通/艾訊/凌華)、智慧醫療(醫揚/安勤/鈺緯/威強電)、資安(瑞祺電通/其陽/立端)、零售設備博弈(虹堡/伍豐/飛捷/振樺電)、智慧場域系統整合(樺漢/研華)。12/30族群高檔震盪換手(-2.6%)，瑞祺電通早盤漲停收+5.8%，立端成交近60億收平盤",
                    "stocks": [
                        {"id": "6579", "name": "研揚", "role": "AI邊緣運算，外資連21買/估EPS 12元"},
                        {"id": "8050", "name": "廣積", "role": "AI邊緣運算，訂單看到2028年"},
                        {"id": "6570", "name": "維田", "role": "強固型車載，估EPS 3.3元"},
                        {"id": "3005", "name": "神基", "role": "強固型車載，估EPS 8.8元"},
                        {"id": "3416", "name": "融程電", "role": "強固型車載，估EPS 10元"},
                        {"id": "6922", "name": "宸曜", "role": "強固型車載，累計+54.8%/估EPS 15元"},
                        {"id": "8234", "name": "新漢", "role": "智慧工廠，估EPS 1.3元"},
                        {"id": "2397", "name": "友通", "role": "智慧工廠，估EPS 4.6元"},
                        {"id": "3088", "name": "艾訊", "role": "智慧工廠，累計+48.3%/估EPS 9元"},
                        {"id": "6166", "name": "凌華", "role": "智慧工廠，估EPS 6元"},
                        {"id": "6569", "name": "醫揚", "role": "智慧醫療，估EPS 4元"},
                        {"id": "3479", "name": "安勤", "role": "智慧醫療，估EPS 8元"},
                        {"id": "4153", "name": "鈺緯", "role": "智慧醫療，估EPS 1.7元"},
                        {"id": "3022", "name": "威強電", "role": "智慧醫療，估EPS 7.5元"},
                        {"id": "6416", "name": "瑞祺電通", "role": "資安，12/30收+5.8%達220.5元"},
                        {"id": "3564", "name": "其陽", "role": "資安，估EPS 1元"},
                        {"id": "6245", "name": "立端", "role": "資安，成交近60億換手"},
                        {"id": "5258", "name": "虹堡", "role": "零售博弈，估EPS 3元"},
                        {"id": "8076", "name": "伍豐", "role": "零售博弈，估EPS 0.7元"},
                        {"id": "6206", "name": "飛捷", "role": "零售博弈，估PE 12倍"},
                        {"id": "8114", "name": "振樺電", "role": "零售博弈，估PE 12倍"},
                        {"id": "6414", "name": "樺漢", "role": "智慧場域系統整合，估EPS 28元"},
                        {"id": "2395", "name": "研華", "role": "智慧場域系統整合，累計+57.1%/估EPS 24元"}
                    ],
                    "mentioned_unlisted_or_peers": []
                }
            },
            "report_entry": {
                "date": "2026-12-30",
                "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
                "headline": "IPC高檔換手(-2.6%)、廣積訂單看到2028！DIGITIMES估全球伺服器5年CAGR 9%",
                "summary": "IPC連日飆漲後分歧換手，瑞祺電通早盤漲停收+5.8%，立端成交近60億收平；廣積11月EPS 0.27元(+286%)網安占55%。AI伺服器方面，DIGITIMES估2026-2031 CAGR 9%(鴻海/廣達受惠)，英業達追加2.2億美元擴休士頓廠，永擎前11月358.4億創高。"
            }
        },
        {
            "main_industry": "網通/電信與光通訊",
            "wanbao_70_sector": "網通/電信產業 (208檔, 12/30 +0.98%, 2,922億) / 電信服務 (+1.83%) / InP磷化銦 (+0.14%)",
            "report_entry": {
                "date": "2026-12-30",
                "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
                "headline": "陸光模組喊漲800G+10%/1.6T+25-30%！非紅受惠股買盤湧入，台灣大結盟伊藤忠",
                "summary": "陸廠喊漲光通訊模組激勵華星光/波若威/眾達-KY/前鼎受惠預期，法人大買波若威852張、華星光608張；泰谷70mW CW-LD進入試產鎖定800G明年Q2量產；東典光電11月轉盈漲停；台灣大結盟日本伊藤忠拓跨境ICT。"
            }
        },
        {
            "main_industry": "PCB/MB產業",
            "wanbao_70_sector": "PCB/MB產業 (85檔, 12/30 -0.22%, 1,078億)",
            "report_entry": {
                "date": "2026-12-30",
                "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
                "headline": "載板強弱分歧！欣興續漲3.78%收631元，主動ETF連10日淨加碼6,758張",
                "summary": "欣興(3037)獲00406A(+2,000張)/00982A(+300張)/00410A(+20張)合計加碼2,320張，近10日淨加碼6,758張扭轉前期賣壓；南電(-1.5%)拉回整理，華通遭三大法人賣超13.05億居上市金額第1。"
            }
        },
        {
            "main_industry": "觀光餐飲與航運旅遊",
            "wanbao_70_sector": "陸海空運輸 (40檔, 12/30 +2.67%, 77.41億) / 觀光百貨通路 (+0.88%)",
            "report_entry": {
                "date": "2026-12-30",
                "source_file": "reports/12月份/萬寶晚報-12_30.pdf",
                "headline": "陸海空運輸強漲2.67%！陽明/長榮居上市法人買超前二，長榮航外資連14買",
                "summary": "資金流向航運防禦股，陽明買超9,810張居上市張數第1、長榮買超7,483張(+20.17億)居上市雙亞；長榮航外資連14買累計21.44萬張、裕民/慧洋-KY投信連15/13買。"
            }
        }
    ],
    "chips_updates": chips_list,
    "stocks_updates": stocks_ind_1230 + stocks_1230_evening
}

output_path = os.path.join(BATCHES_DIR, "batch_37_1230.json")
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(batch_data, f, ensure_ascii=False, indent=2)

print(f"✅ 成功生成批次檔: {output_path} (個股解析: {len(batch_data['stocks_updates'])} 筆, 籌碼: {len(chips_list)} 筆)")

# 同步更新 macro_trends.json
trends_path = os.path.join(JSON_DIR, "macro_trends.json")
if os.path.exists(trends_path):
    with open(trends_path, "r", encoding="utf-8") as f:
        trends_data = json.load(f)
else:
    trends_data = {"updated_at": "", "schema_version": "1.0", "trends": []}

new_trends = [
    {
        "id": "trend_20261230_01",
        "date": "2026-12-30",
        "category": "資金與籌碼結構",
        "title": "拉尾盤上3萬9！加權量縮收39,076點(+301點)，11/9以來官股狂買2,196億台積電、明拚4萬封關",
        "countries": ["台灣", "美國", "日本", "韓國"],
        "source_org": "萬寶晚報頭版 / 華山論劍 / 亞洲股市",
        "impact_horizon": "2026 Q4 - 2027 Q1",
        "sentiment": "偏多拉積護盤（上市521家上漲/16漲停、上櫃420家上漲/34漲停，但量縮至4,584億且外資續賣164億，須補量站穩年線）",
        "topic_thread": "2026封關前國安基金拉積護盤、日韓股市封關與2027元月資金回補",
        "affected_industries": ["半導體與設備檢測", "綜合資訊軟體服務", "觀光餐飲與航運旅遊"],
        "related_stocks": [
            {"id": "2330", "name": "台積電", "type": "台股"},
            {"id": "2454", "name": "聯發科", "type": "台股"},
            {"id": "3443", "name": "創意", "type": "台股"},
            {"id": "2609", "name": "陽明", "type": "台股"},
            {"id": "2603", "name": "長榮", "type": "台股"}
        ],
        "summary": "受Google Gemini程式碼遭竊與美10債殖利率升破5.1%(12/4以來高)拖累，美股四大指數收黑、費半跌1.94%。台股12/30早盤重挫401點後尾盤急拉台積電(漲35元貢獻約278點)，終場漲301.47點(+0.78%)收39,075.91點(量縮至4,584.11億)，OTC小跌0.26%。集中三大法人外資-164/投信+15/自營+64億(今年外資賣超3.49兆/投信買超1.33兆)，櫃買外資-72/投信+43/自營+5億。11/9~12/29八大官股狂買台積電2,196億。日韓封關兩樣情：日經全年+21.3%、KOSPI全年+22.9%。",
        "source_pdf": "reports/12月份/萬寶晚報-12_30.pdf",
        "source_page": "p.1-3, p.6"
    },
    {
        "id": "trend_20261230_02",
        "date": "2026-12-30",
        "category": "科技與產業創新",
        "title": "Google Gemini程式碼遭竊引爆AI監管疑慮！美眾院2/9召開巨頭聽證會、7檔資安股漲停",
        "countries": ["美國", "台灣", "全球"],
        "source_org": "萬寶晚報頭版 / 總司令點將錄 / 今晚HOT NEWS",
        "impact_horizon": "2027 Q1 - 2027",
        "sentiment": "結構分化（資安/PQC/FIDO族群狂飆7.62%居冠；AI算力巨頭面臨監管聽證與循環融資質疑）",
        "topic_thread": "Gemini洩密、美AI監管聽證、輝達2兆參數模型與亞馬遜800億美元貸款質疑",
        "affected_industries": ["綜合資訊軟體服務", "AI伺服器硬體、機構件與周邊"],
        "related_stocks": [
            {"id": "7765", "name": "中華資安", "type": "台股"},
            {"id": "6690", "name": "安碁資訊", "type": "台股"},
            {"id": "6214", "name": "精誠", "type": "台股"},
            {"id": "6590", "name": "普鴻", "type": "台股"},
            {"id": "6865", "name": "偉康科技", "type": "台股"},
            {"id": "2317", "name": "鴻海", "type": "台股"}
        ],
        "summary": "Google Gemini模型程式碼遭竊點燃AI資安危機，OpenAI/Anthropic/Alphabet/Meta/SpaceX執行長將於2027/2/9出席美眾院聽證會引發監管疑慮；同時輝達開發2兆參數旗艦模型(Nemotron 4 Ultra)，放空機構Culper Research質疑亞馬遜800億美元貸款額度形成循環融資。台灣資安族群逆勢飆升：中華資安/安碁資訊/全景軟體/精誠/敦陽科/叡揚/奧義賽博-KY創七檔漲停，金管會明年Q1底淘汰簡訊OTP另推升FIDO題材。",
        "source_pdf": "reports/12月份/萬寶晚報-12_30.pdf",
        "source_page": "p.1-3, p.5, p.8, p.10-11"
    },
    {
        "id": "trend_20261230_03",
        "date": "2026-12-30",
        "category": "科技與產業創新",
        "title": "電子檢測驗證成交占比升溫3倍居70大第1(+3.2%)！汎銓11月創高、耕興貼新高",
        "countries": ["台灣", "美國", "日本", "中國"],
        "source_org": "萬寶產業報告-電子檢測驗證服務",
        "impact_horizon": "2026 Q4 - 2027",
        "sentiment": "偏多轉強（近5日法人買超732張居比重第6、今年+38.5%勝大盤，7檔11月營收月增全正）",
        "topic_thread": "電子檢測驗證服務、AI晶片/CPO分析需求與海外據點貢獻",
        "affected_industries": ["半導體與設備檢測", "網通/電信與光通訊"],
        "related_stocks": [
            {"id": "6146", "name": "耕興", "type": "台股"},
            {"id": "6830", "name": "汎銓", "type": "台股"},
            {"id": "3587", "name": "閎康", "type": "台股"},
            {"id": "3289", "name": "宜特", "type": "台股"},
            {"id": "2459", "name": "敦吉", "type": "台股"}
        ],
        "summary": "12/30電子檢測驗證服務7檔大漲3.2%(遠勝加權+0.8%/櫃買-0.3%)，成交值11.1億占大盤0.18%(近20日0.06%之3倍)升溫幅度居70大第1。近5日法人買732張(外資+535/投信+190)，近20日買1,799張。11月營收合計22.5億(+13.3%)，汎銓+33.1%創新高受惠CPO與海外據點、閎康+23.4%居次，耕興近5日+9.74%貼近241元高點。",
        "source_pdf": "reports/12月份/萬寶產業報告-1230(萬寶晚報贈品).pdf",
        "source_page": "p.1-3"
    },
    {
        "id": "trend_20261230_04",
        "date": "2026-12-30",
        "category": "總體經濟與政策",
        "title": "中研院估台灣2027年GDP衝7.16%國內最高！DIGITIMES看好全球伺服器5年CAGR 9%、陸光模組喊漲",
        "countries": ["台灣", "中國", "全球"],
        "source_org": "萬寶晚報 今晚HOT NEWS / 今晚產業新聞",
        "impact_horizon": "2027 - 2031",
        "sentiment": "結構分化（台灣內外需動能強勁、AI伺服器與非紅光通訊受惠；消費規MLCC現貨價亮警訊）",
        "topic_thread": "2027台灣GDP預期、AI伺服器出貨成長、光通訊模組漲價與MLCC合約分歧",
        "affected_industries": ["AI伺服器硬體、機構件與周邊", "網通/電信與光通訊", "被動元件產業"],
        "related_stocks": [
            {"id": "2317", "name": "鴻海", "type": "台股"},
            {"id": "2382", "name": "廣達", "type": "台股"},
            {"id": "4979", "name": "華星光", "type": "台股"},
            {"id": "3163", "name": "波若威", "type": "台股"},
            {"id": "6526", "name": "達發", "type": "台股"},
            {"id": "2379", "name": "瑞昱", "type": "台股"}
        ],
        "summary": "中研院預測2027台灣GDP成長7.16%(國內最高，內需+3.04%、國外淨需求+4.12%、CPI 2.04%)，卓榮泰估2026成長13.28%/2027成長6.5%。產業面：DIGITIMES估2026-2031全球伺服器CAGR 9%(2031破2,900萬台，明年受供電與載板放緩至+9.6%)；陸800G/1.6T光模組傳喊漲10%-30%激勵非紅供應鏈；TrendForce指明年Q1 MLCC合約價分化(AI規格仍缺但深圳消費規現貨跌逾Q3漲幅一半)。",
        "source_pdf": "reports/12月份/萬寶晚報-12_30.pdf",
        "source_page": "p.5-6"
    },
    {
        "id": "trend_20261230_05",
        "date": "2026-12-30",
        "category": "資金與籌碼結構",
        "title": "00406A狂掃欣興2,000張(近10日淨買6,758張)！外資反手大砍00406A 19.67萬張、瑞銀調查富豪降AI曝險",
        "countries": ["台灣", "全球"],
        "source_org": "萬寶晚報 ETF Watch / 今晚HOT NEWS",
        "impact_horizon": "2026 Q4 - 2027",
        "sentiment": "中性偏分歧（主動ETF大舉換股和碩/華新/宏碁/欣興、大砍文曄/大聯大/緯創；全球富豪降AI轉向已開發市場）",
        "topic_thread": "主動ETF換股動向與全球機構資金配置轉移",
        "affected_industries": ["PCB/MB產業", "AI伺服器硬體、機構件與周邊", "金融保險產業"],
        "related_stocks": [
            {"id": "3037", "name": "欣興", "type": "台股"},
            {"id": "4938", "name": "和碩", "type": "台股"},
            {"id": "1605", "name": "華新", "type": "台股"},
            {"id": "3036", "name": "文曄", "type": "台股"},
            {"id": "3702", "name": "大聯大", "type": "台股"},
            {"id": "3529", "name": "力旺", "type": "台股"}
        ],
        "summary": "12/30主動ETF(納入24/27檔)：欣興獲3檔加碼2,320張(00406A+2,000張至7,078張)，近10日淨加碼6,758張；力旺連6日淨增516張但本日僅+8張力道明顯轉弱；00985A大換股新建和碩3,347張、加碼華新2,569張/宏碁1,779張，同時大砍大聯大1,686張、文曄957張(加00992A合計-1,821張)。外資昨買00406A 8.4萬張今反手賣19.67萬張。全球資金：瑞銀調查111名億萬富豪，54%明年加碼已開發市場並降低AI曝險。",
        "source_pdf": "reports/12月份/萬寶晚報-12_30.pdf",
        "source_page": "p.5, p.14-15"
    }
]

existing_ids = {t.get("id") for t in trends_data.get("trends", [])}
for nt in new_trends:
    if nt["id"] not in existing_ids:
        trends_data.setdefault("trends", []).append(nt)
    else:
        for idx, t in enumerate(trends_data["trends"]):
            if t.get("id") == nt["id"]:
                trends_data["trends"][idx] = nt

trends_data["trends"].sort(key=lambda x: (x.get("date", ""), x.get("id", "")), reverse=True)
trends_data["updated_at"] = datetime.now().astimezone().isoformat(timespec="seconds")

with open(trends_path, "w", encoding="utf-8") as f:
    json.dump(trends_data, f, ensure_ascii=False, indent=2)

print(f"✅ 成功更新 macro_trends.json，目前共 {len(trends_data['trends'])} 筆趨勢")
