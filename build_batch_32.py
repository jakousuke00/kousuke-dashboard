# -*- coding: utf-8 -*-
import os
import json
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
JSON_DIR = os.path.join(BASE_DIR, "json_data")
BATCHES_DIR = os.path.join(JSON_DIR, "batches")
os.makedirs(BATCHES_DIR, exist_ok=True)

# 2026-12-22 3C消費通路產業報告 & 萬寶晚報 籌碼資料 (chips_list)
chips_list = [
    # ================= 2026-12-22 3C消費通路產業報告 籌碼紀錄 =================
    {"stock_id": "2328", "stock_name": "廣宇", "date": "2026-12-22", "category": "3C消費通路報告外資買超第1", "detail": "12/22漲4.2%收46.45元，近5日大漲16.71%居表列第1；近5日外資買超2,361張居冠，近20日成交36.4億元表列最高"},
    {"stock_id": "2362", "stock_name": "藍天", "date": "2026-12-22", "category": "3C消費通路報告外資買超", "detail": "12/22收39.40元，近5日漲10.36%；近5日外資買超124張，近20日成交2.9億元，PBR 0.47倍、殖利率5.19%"},
    {"stock_id": "2392", "stock_name": "正崴", "date": "2026-12-22", "category": "3C消費通路報告外資買超", "detail": "12/22收28.15元，近5日漲5.83%；近5日外資買超159張，近20日成交5.6億元，估P/E僅2.8倍表列最低"},
    {"stock_id": "2373", "stock_name": "震旦行", "date": "2026-12-22", "category": "3C消費通路報告外資微買", "detail": "12/22收53.40元，近5日漲5.33%；近5日外資買超33張，近20日法人買超29張，殖利率6.92%表列最高"},
    {"stock_id": "2430", "stock_name": "燦坤", "date": "2026-12-22", "category": "3C消費通路報告外資微買", "detail": "12/22平盤收15.60元(近52週低點14.90元)，近5日漲3.65%；近5日外資買超45張"},
    {"stock_id": "6154", "stock_name": "順發", "date": "2026-12-22", "category": "3C消費通路報告外資微買", "detail": "12/22收13.65元，近5日漲3.41%；近5日外資微買2張"},
    {"stock_id": "6281", "stock_name": "全國電", "date": "2026-12-22", "category": "3C消費通路報告外資微買", "detail": "12/22收48.75元，近5日漲1.46%；近5日外資微買17張"},

    # ================= 2026-12-22 三大法人合計買賣超 TOP 10 (上市) =================
    {"stock_id": "3704", "stock_name": "合勤控", "date": "2026-12-22", "category": "三大法人合計買超(上市張數第1/金額第9)", "detail": "12/22漲停，三大法人買超12,085張，金額+6.74億元居上市張數第1"},
    {"stock_id": "2344", "stock_name": "華邦電", "date": "2026-12-22", "category": "三大法人合計買超(上市張數第2/金額第5)", "detail": "買超11,943張，金額+12.42億元"},
    {"stock_id": "3706", "stock_name": "神達", "date": "2026-12-22", "category": "三大法人合計買超(上市張數第3)", "detail": "買超6,535張，金額+4.72億元"},
    {"stock_id": "5388", "stock_name": "中磊", "date": "2026-12-22", "category": "三大法人合計買超(上市張數第4)", "detail": "12/22漲停，買超4,975張，金額+4.64億元"},
    {"stock_id": "6285", "stock_name": "啟碁", "date": "2026-12-22", "category": "三大法人合計買超(上市張數第5/金額第4) / 主動型ETF加碼第9", "detail": "12/22續漲2.5元，三大法人買超4,465張(+12.48億元)；主動ETF加碼+730張(持有8,617張，11檔持有)"},
    {"stock_id": "2337", "stock_name": "旺宏", "date": "2026-12-22", "category": "三大法人合計買超(上市張數第6)", "detail": "買超3,952張，金額+2.44億元"},
    {"stock_id": "3045", "stock_name": "台灣大", "date": "2026-12-22", "category": "三大法人合計買超(上市張數第7)", "detail": "買超3,823張，金額+4.84億元"},
    {"stock_id": "2609", "stock_name": "陽明", "date": "2026-12-22", "category": "三大法人合計買超(上市張數第8)", "detail": "買超3,783張，金額+2.3億元"},
    {"stock_id": "2316", "stock_name": "楠梓電", "date": "2026-12-22", "category": "三大法人合計買超(上市張數第9) / 主動型ETF加碼第2", "detail": "12/22逆勢漲停，三大法人買超3,418張(+4.99億元)；00982A大買+3,218張(持有6,870張)"},
    {"stock_id": "3036", "stock_name": "文曄", "date": "2026-12-22", "category": "三大法人合計買超(上市張數第10/金額第10) / 主動型ETF減碼第2", "detail": "三大法人買超3,369張(+6.45億元)；主動ETF減碼-3,218張(持有11,414張，6檔持有)"},
    {"stock_id": "2379", "stock_name": "瑞昱", "date": "2026-12-22", "category": "三大法人合計買超(上市金額第1) / 主動型ETF加碼第19", "detail": "三大法人買超1,923張(+16.34億元)居上市金額第1；主動ETF加碼+150張(持有1,139張，5檔持有)"},
    {"stock_id": "6526", "stock_name": "達發", "date": "2026-12-22", "category": "三大法人合計買超(上市金額第2) / 主動型ETF減碼第14", "detail": "12/22漲停收925元，三大法人買超1,658張(+15.33億元)；主動ETF減碼-107張(持有645張，7檔持有)"},
    {"stock_id": "6446", "stock_name": "藥華藥", "date": "2026-12-22", "category": "三大法人合計買超(上市金額第3) / 主動型ETF加碼第20", "detail": "12/22漲2.71%收1,325元，三大法人買超1,152張(+15.26億元)；主動ETF 2檔加碼+111張(持有1,727張，9檔持有)"},
    {"stock_id": "2049", "stock_name": "上銀", "date": "2026-12-22", "category": "三大法人合計買超(上市金額第6)", "detail": "12/22大漲28.5元收411元，買超2,687張，金額+11.04億元"},
    {"stock_id": "2451", "stock_name": "創見", "date": "2026-12-22", "category": "三大法人合計買超(上市金額第7)", "detail": "買超3,180張，金額+9.14億元"},
    {"stock_id": "2454", "stock_name": "聯發科", "date": "2026-12-22", "category": "三大法人合計買超(上市金額第8)", "detail": "買超188張，金額+6.99億元"},

    {"stock_id": "2891", "stock_name": "中信金", "date": "2026-12-22", "category": "三大法人合計賣超(上市張數第1/金額第3) / 主動型ETF加碼第3", "detail": "三大法人賣超41,997張(-23.14億元)居上市張數第1；惟主動ETF逆勢加碼+2,000張(持有22,793張，4檔持有)"},
    {"stock_id": "2890", "stock_name": "永豐金", "date": "2026-12-22", "category": "三大法人合計賣超(上市張數第2/金額第6)", "detail": "賣超31,361張，金額-10.19億元"},
    {"stock_id": "2880", "stock_name": "華南金", "date": "2026-12-22", "category": "三大法人合計賣超(上市張數第3/金額第8)", "detail": "賣超26,389張，金額-9.18億元"},
    {"stock_id": "2886", "stock_name": "兆豐金", "date": "2026-12-22", "category": "三大法人合計賣超(上市張數第4/金額第7) / 主動型ETF減碼第4", "detail": "賣超22,528張(-9.51億元)；主動ETF減碼-670張(持有29,100張，5檔持有)"},
    {"stock_id": "2303", "stock_name": "聯電", "date": "2026-12-22", "category": "三大法人合計賣超(上市張數第5/金額第4) / 主動型ETF減碼第1", "detail": "三大法人賣超14,123張(-12.13億元)；00981A一口氣大砍16,368張(減逾1/4持股)，近10日5檔主動ETF淨減20,015張"},
    {"stock_id": "2801", "stock_name": "彰銀", "date": "2026-12-22", "category": "三大法人合計賣超(上市張數第6)", "detail": "賣超11,915張，金額-2.75億元"},
    {"stock_id": "2892", "stock_name": "第一金", "date": "2026-12-22", "category": "三大法人合計賣超(上市張數第7)", "detail": "賣超9,937張，金額-3.28億元"},
    {"stock_id": "3037", "stock_name": "欣興", "date": "2026-12-22", "category": "三大法人合計賣超(上市張數第8/金額第2) / 主動型ETF減碼第5", "detail": "12/22跌停(-9.98%)，三大法人賣超8,624張(-50.54億元)；主動ETF 3檔淨減571張(持有47,686張，00406A仍持3,978張)"},
    {"stock_id": "2845", "stock_name": "遠東銀", "date": "2026-12-22", "category": "三大法人合計賣超(上市張數第9)", "detail": "賣超7,256張，金額-0.83億元"},
    {"stock_id": "2618", "stock_name": "長榮航", "date": "2026-12-22", "category": "三大法人合計賣超(上市張數第10)", "detail": "賣超5,646張，金額-2.64億元"},
    {"stock_id": "2330", "stock_name": "台積電", "date": "2026-12-22", "category": "三大法人合計賣超(上市金額第1) / 八大行庫大賣", "detail": "三大法人賣超5,472張(-117.37億元)居上市金額第1；另八大行庫昨日趁大漲反手大賣台積電38.2億元"},
    {"stock_id": "3711", "stock_name": "日月光投控", "date": "2026-12-22", "category": "三大法人合計賣超(上市金額第5)", "detail": "賣超2,214張，金額-11.74億元"},
    {"stock_id": "3189", "stock_name": "景碩", "date": "2026-12-22", "category": "三大法人合計賣超(上市金額第9) / 主動型ETF減碼第6", "detail": "12/22跌8.7%收393.5元，三大法人賣超2,276張(-8.95億元)；主動ETF減碼-511張(持有8,768張)"},
    {"stock_id": "2308", "stock_name": "台達電", "date": "2026-12-22", "category": "三大法人合計賣超(上市金額第10)", "detail": "賣超828張，金額-8.77億元"},

    # ================= 2026-12-22 三大法人合計買賣超 TOP 10 (上櫃) =================
    {"stock_id": "3260", "stock_name": "威剛", "date": "2026-12-22", "category": "三大法人合計買超(上櫃張數第1/金額第3)", "detail": "買超2,517張，金額+8.61億元居上櫃張數第1"},
    {"stock_id": "4147", "stock_name": "中裕", "date": "2026-12-22", "category": "三大法人合計買超(上櫃張數第2/金額第7)", "detail": "12/22大量換手拉漲停收69.8元，買超2,374張(+1.66億元)"},
    {"stock_id": "8050", "stock_name": "廣積", "date": "2026-12-22", "category": "三大法人合計買超(上櫃張數第3/金額第9)", "detail": "12/22漲3.9元，買超2,081張(+1.53億元)"},
    {"stock_id": "1785", "stock_name": "光洋科", "date": "2026-12-22", "category": "三大法人合計買超(上櫃張數第4)", "detail": "買超901張，金額+0.73億元"},
    {"stock_id": "6245", "stock_name": "立端", "date": "2026-12-22", "category": "三大法人合計買超(上櫃張數第5/金額第10)", "detail": "買超817張，金額+1.31億元"},
    {"stock_id": "8299", "stock_name": "群聯", "date": "2026-12-22", "category": "三大法人合計買超(上櫃張數第6/金額第2)", "detail": "買超728張，金額+11.65億元居上櫃金額第2"},
    {"stock_id": "5457", "stock_name": "宣德", "date": "2026-12-22", "category": "三大法人合計買超(上櫃張數第7)", "detail": "買超688張，金額+0.18億元"},
    {"stock_id": "6147", "stock_name": "頎邦", "date": "2026-12-22", "category": "三大法人合計買超(上櫃張數第8)", "detail": "買超659張，金額+0.91億元"},
    {"stock_id": "4743", "stock_name": "合一", "date": "2026-12-22", "category": "三大法人合計買超(上櫃張數第9)", "detail": "買超623張，金額+0.31億元"},
    {"stock_id": "4105", "stock_name": "東洋", "date": "2026-12-22", "category": "三大法人合計買超(上櫃張數第10)", "detail": "買超579張，金額+0.52億元"},
    {"stock_id": "3529", "stock_name": "力旺", "date": "2026-12-22", "category": "三大法人合計買超(上櫃金額第1)", "detail": "12/22大漲210元收4,025元突破四千正式超越聯發科，三大法人買超555張(+22.36億元)居上櫃金額第1"},
    {"stock_id": "3491", "stock_name": "昇達科", "date": "2026-12-22", "category": "三大法人合計買超(上櫃金額第4)", "detail": "買超184張，金額+2.99億元"},
    {"stock_id": "5274", "stock_name": "信驊", "date": "2026-12-22", "category": "三大法人合計買超(上櫃金額第5)", "detail": "買超17張，金額+2.06億元"},
    {"stock_id": "5289", "stock_name": "宜鼎", "date": "2026-12-22", "category": "三大法人合計買超(上櫃金額第6)", "detail": "買超205張，金額+1.7億元"},
    {"stock_id": "6121", "stock_name": "新普", "date": "2026-12-22", "category": "三大法人合計買超(上櫃金額第8)", "detail": "買超500張，金額+1.55億元"},

    {"stock_id": "6488", "stock_name": "環球晶", "date": "2026-12-22", "category": "三大法人合計賣超(上櫃張數第1/金額第1)", "detail": "賣超1,790張，金額-9.84億元居上櫃雙冠"},
    {"stock_id": "3163", "stock_name": "波若威", "date": "2026-12-22", "category": "三大法人合計賣超(上櫃張數第2/金額第3)", "detail": "賣超1,758張，金額-6.58億元"},
    {"stock_id": "6163", "stock_name": "華電網", "date": "2026-12-22", "category": "三大法人合計賣超(上櫃張數第3)", "detail": "賣超1,348張，金額-0.58億元"},
    {"stock_id": "1815", "stock_name": "富喬", "date": "2026-12-22", "category": "三大法人合計賣超(上櫃張數第4)", "detail": "賣超1,174張，金額-1.13億元"},
    {"stock_id": "6221", "stock_name": "晉泰", "date": "2026-12-22", "category": "三大法人合計賣超(上櫃張數第5)", "detail": "賣超1,053張，金額-0.46億元"},
    {"stock_id": "4979", "stock_name": "華星光", "date": "2026-12-22", "category": "三大法人合計賣超(上櫃張數第6/金額第7)", "detail": "賣超856張，金額-2.65億元"},
    {"stock_id": "5904", "stock_name": "寶雅*", "date": "2026-12-22", "category": "三大法人合計賣超(上櫃張數第7)", "detail": "賣超738張，金額-0.43億元"},
    {"stock_id": "3685", "stock_name": "元創精密", "date": "2026-12-22", "category": "三大法人合計賣超(上櫃張數第8)", "detail": "賣超617張，金額-0.23億元"},
    {"stock_id": "8932", "stock_name": "智通*", "date": "2026-12-22", "category": "三大法人合計賣超(上櫃張數第9)", "detail": "賣超578張，金額-0.17億元"},
    {"stock_id": "6182", "stock_name": "合晶", "date": "2026-12-22", "category": "三大法人合計賣超(上櫃張數第10)", "detail": "賣超572張，金額-0.35億元"},
    {"stock_id": "3081", "stock_name": "聯亞", "date": "2026-12-22", "category": "三大法人合計賣超(上櫃金額第2)", "detail": "12/22跌5.7%收1,490元，賣超545張，金額-8.12億元"},
    {"stock_id": "3324", "stock_name": "雙鴻", "date": "2026-12-22", "category": "三大法人合計賣超(上櫃金額第4)", "detail": "賣超453張，金額-3.81億元"},
    {"stock_id": "3293", "stock_name": "鈊象", "date": "2026-12-22", "category": "三大法人合計賣超(上櫃金額第5)", "detail": "賣超335張，金額-2.78億元"},
    {"stock_id": "7856", "stock_name": "漢測", "date": "2026-12-22", "category": "三大法人合計賣超(上櫃金額第6)", "detail": "賣超175張，金額-2.7億元"},
    {"stock_id": "6223", "stock_name": "旺矽", "date": "2026-12-22", "category": "三大法人合計賣超(上櫃金額第8)", "detail": "12/22大跌170元，賣超65張，金額-2.13億元"},
    {"stock_id": "6274", "stock_name": "台燿", "date": "2026-12-22", "category": "三大法人合計賣超(上櫃金額第9)", "detail": "賣超365張，金額-2.06億元"},
    {"stock_id": "6690", "stock_name": "安碁資訊", "date": "2026-12-22", "category": "三大法人合計賣超(上櫃金額第10)", "detail": "賣超453張，金額-1.7億元"},

    # ================= 2026-12-22 主動型ETF合併持股差異焦點 (納入 23/27 檔) =================
    {"stock_id": "1402", "stock_name": "遠東新", "date": "2026-12-22", "category": "主動型ETF加碼第1", "detail": "主動ETF單日加碼+4,036張居第1，持有18,177張(比重1.95%，1檔持有)"},
    {"stock_id": "1802", "stock_name": "台玻", "date": "2026-12-22", "category": "主動型ETF加碼第4", "detail": "加碼+1,909張，持有8,945張(比重2.02%，3檔持有)"},
    {"stock_id": "2313", "stock_name": "華通", "date": "2026-12-22", "category": "主動型ETF加碼第5", "detail": "加碼+1,000張，持有13,798張(比重7.52%，8檔持有)"},
    {"stock_id": "6531", "stock_name": "愛普*", "date": "2026-12-22", "category": "主動型ETF加碼第6", "detail": "2檔加碼+923張，持有3,219張(比重9.00%，5檔持有)"},
    {"stock_id": "8021", "stock_name": "尖點", "date": "2026-12-22", "category": "主動型ETF加碼第7", "detail": "加碼+899張，持有2,501張(比重2.48%，2檔持有)"},
    {"stock_id": "1319", "stock_name": "東陽", "date": "2026-12-22", "category": "主動型ETF新增第8", "detail": "主動ETF新增+800張，持有800張(1檔持有)"},
    {"stock_id": "3231", "stock_name": "緯創", "date": "2026-12-22", "category": "主動型ETF加碼第10", "detail": "2檔加碼+553張，持有18,212張(比重12.87%，12檔持有)"},
    {"stock_id": "3026", "stock_name": "禾伸堂", "date": "2026-12-22", "category": "主動型ETF加碼第11", "detail": "加碼+544張，持有2,327張(3檔持有)"},
    {"stock_id": "6271", "stock_name": "同欣電", "date": "2026-12-22", "category": "主動型ETF加碼第12", "detail": "12/22逆勢漲14元，2檔加碼+518張，持有4,456張(3檔持有)"},
    {"stock_id": "2881", "stock_name": "富邦金", "date": "2026-12-22", "category": "主動型ETF加碼第13", "detail": "加碼+300張，持有8,200張(5檔持有)"},
    {"stock_id": "3665", "stock_name": "貿聯-KY", "date": "2026-12-22", "category": "主動型ETF加碼第14", "detail": "加碼+300張，持有9,938張(比重21.09%，12檔持有)"},
    {"stock_id": "3596", "stock_name": "智易", "date": "2026-12-22", "category": "主動型ETF加碼第15", "detail": "12/22漲停，加碼+300張，持有609張(2檔持有)"},
    {"stock_id": "2395", "stock_name": "研華", "date": "2026-12-22", "category": "主動型ETF加碼第16", "detail": "加碼+242張，持有3,416張(比重17.32%，11檔持有)"},
    {"stock_id": "2455", "stock_name": "全新", "date": "2026-12-22", "category": "主動型ETF加碼第17", "detail": "2檔加碼+213張，持有3,827張(比重12.56%，10檔持有)"},
    {"stock_id": "7750", "stock_name": "新代", "date": "2026-12-22", "category": "主動型ETF加碼第18", "detail": "12/22千金股唯一漲停收1,790元，加碼+151張，持有295張(2檔持有)"},
    {"stock_id": "4958", "stock_name": "臻鼎-KY", "date": "2026-12-22", "category": "主動型ETF減碼第3", "detail": "減碼-1,500張，持有3,752張(7檔持有)"},
    {"stock_id": "2383", "stock_name": "台光電", "date": "2026-12-22", "category": "主動型ETF減碼第7", "detail": "減碼-473張，持有14,274張(比重119.37%，23檔持有)"},
    {"stock_id": "3264", "stock_name": "欣銓", "date": "2026-12-22", "category": "主動型ETF減碼第8", "detail": "減碼-346張，持有15,008張(12檔持有)"},
    {"stock_id": "2327", "stock_name": "國巨*", "date": "2026-12-22", "category": "主動型ETF減碼第9", "detail": "減碼-300張，持有31,695張(9檔持有)"},
    {"stock_id": "3105", "stock_name": "穩懋", "date": "2026-12-22", "category": "主動型ETF減碼第10", "detail": "減碼-289張，持有13,861張(比重31.79%，12檔持有)"},
    {"stock_id": "6715", "stock_name": "嘉基", "date": "2026-12-22", "category": "主動型ETF減碼第11", "detail": "減碼-250張，持有2,034張(1檔持有)"},
    {"stock_id": "2345", "stock_name": "智邦", "date": "2026-12-22", "category": "主動型ETF減碼第12", "detail": "12/22跌停(-9.78%)收1,660元，主動ETF減碼-231張(持有18,219張，比重51.90%，17檔持有)"},
    {"stock_id": "7769", "stock_name": "鴻勁", "date": "2026-12-22", "category": "主動型ETF減碼第13", "detail": "2檔減碼-169張，持有704張(6檔持有)"},
    {"stock_id": "8358", "stock_name": "金居", "date": "2026-12-22", "category": "主動型ETF減碼第15", "detail": "減碼-90張，持有3,023張(6檔持有)"},
    {"stock_id": "6805", "stock_name": "富世達", "date": "2026-12-22", "category": "主動型ETF減碼第16", "detail": "3檔減碼-78張，持有4,317張(比重10.04%，10檔持有)"},
    {"stock_id": "6510", "stock_name": "精測", "date": "2026-12-22", "category": "主動型ETF減碼第17", "detail": "減碼-50張，持有1,331張(比重10.09%，8檔持有)"},
    {"stock_id": "8046", "stock_name": "南電", "date": "2026-12-22", "category": "主動型ETF減碼第18", "detail": "減碼-46張，持有6,344張(比重11.48%，9檔持有)"},
]

# 2026-12-22 3C消費通路產業報告 (7檔)
stocks_ind_1222 = [
    {
        "stock_id": "2328", "stock_name": "廣宇", "main_industry": "3C消費通路",
        "sub_industries": ["3C消費通路", "製造與電子零組件"],
        "theme_tags": ["AI伺服器出貨帶動", "11月營收年增76.6%", "近5日漲16.71%表列第1"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶產業報告-3C消費通路", "category_mentioned": "製造與電子零組件"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶產業報告-1222(萬寶晚報贈品).pdf",
            "title": "AI伺服器出貨激勵11月營收年增76.6%！近5日漲16.7%居冠，估P/E達154.8倍",
            "close_price": 46.45, "est_eps": 0.3, "est_pe": 154.8,
            "content": "廣宇(2328)12/22逆勢漲4.2%收46.45元，近5日大漲16.71%居3C消費通路第1；近20日成交36.4億元遠高於同業，外資近5日買超2,361張。11月營收月增42.3%、年增76.6%(累計年增5.6%)，主因AI伺服器出貨增加。惟萬寶估2026 EPS僅0.3元(預估P/E 154.8倍、近四季P/E 117.4倍)，獲利落差仍待後續財報驗證。",
            "key_points": ["11月營收月增42.3%/年增76.6%，AI伺服器出貨驅動", "外資近5日買2,361張，但估EPS僅0.3元(P/E 154.8倍)"]
        }
    },
    {
        "stock_id": "2362", "stock_name": "藍天", "main_industry": "3C消費通路",
        "sub_industries": ["3C消費通路", "製造與電子零組件"],
        "theme_tags": ["11月營收年增30.5%", "累計年增14.9%表列最高", "低PBR 0.47倍/殖利率5.19%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶產業報告-3C消費通路", "category_mentioned": "製造與電子零組件"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶產業報告-1222(萬寶晚報贈品).pdf",
            "title": "11月營收年增30.5%(累計+14.9%最強)，PBR僅0.47倍/殖利率5.19%",
            "close_price": 39.4, "est_eps": 4.2, "est_pe": 9.4,
            "content": "藍天(2362)12/22收39.40元，近5日漲10.36%；11月營收月增17.4%、年增30.5%，今年累計年增14.9%表列最高。外資近5日買超124張，近四季P/E 8.4倍、PBR 0.47倍、殖利率5.19%。萬寶估2026 EPS 4.2元(P/E 9.4倍)。",
            "key_points": ["11月營收年增30.5%、累計+14.9%表列第1", "估EPS 4.2元(P/E 9.4倍)，PBR 0.47倍、殖利率5.19%"]
        }
    },
    {
        "stock_id": "2392", "stock_name": "正崴", "main_industry": "3C消費通路",
        "sub_industries": ["3C消費通路", "製造與電子零組件"],
        "theme_tags": ["估本益比2.8倍表列最低", "11月營收年減6.1%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶產業報告-3C消費通路", "category_mentioned": "製造與電子零組件"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶產業報告-1222(萬寶晚報贈品).pdf",
            "title": "近5日漲5.83%、外資買超159張，估2026 EPS 10元/P/E僅2.8倍",
            "close_price": 28.15, "est_eps": 10.0, "est_pe": 2.8,
            "content": "正崴(2392)12/22收28.15元，近5日漲5.83%；11月營收年減6.1%、今年累計年減26.1%，近5日外資買超159張，近20日成交5.6億元。萬寶估2026 EPS 10.0元(P/E僅2.8倍)。",
            "key_points": ["估2026 EPS 10.0元(P/E僅2.8倍)", "11月營收年減6.1%、累計年減26.1%"]
        }
    },
    {
        "stock_id": "2373", "stock_name": "震旦行", "main_industry": "3C消費通路",
        "sub_industries": ["3C消費通路", "辦公設備"],
        "theme_tags": ["殖利率6.92%表列最高", "11月營收月增3.9%/年減0.5%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶產業報告-3C消費通路", "category_mentioned": "辦公設備"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶產業報告-1222(萬寶晚報贈品).pdf",
            "title": "殖利率6.92%表列最高！近20日法人買超29張，估EPS 4.1元",
            "close_price": 53.4, "est_eps": 4.1, "est_pe": 13.0,
            "content": "震旦行(2373)12/22收53.40元，近5日漲5.33%；近5日外資買超33張、近20日法人買超29張。11月營收月增3.9%、年減0.5%(累計年減2.0%)，殖利率6.92%表列最高。萬寶估2026 EPS 4.1元(P/E 13.0倍)。",
            "key_points": ["殖利率6.92%表列最高，估EPS 4.1元(P/E 13.0倍)"]
        }
    },
    {
        "stock_id": "2430", "stock_name": "燦坤", "main_industry": "3C消費通路",
        "sub_industries": ["3C消費通路", "3C零售通路"],
        "theme_tags": ["今年股價跌29.2%近52週低點", "11月營收年減8.9%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶產業報告-3C消費通路", "category_mentioned": "3C零售通路"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶產業報告-1222(萬寶晚報贈品).pdf",
            "title": "收15.6元近52週低點(14.9元)，11月營收年減8.9%",
            "close_price": 15.6, "est_eps": 0.5, "est_pe": 31.2,
            "content": "燦坤(2430)12/22平盤收15.60元(今年跌29.2%，逼近52週低點14.90元)，近5日漲3.65%；11月營收月減5.1%、年減8.9%，近5日外資買超45張。萬寶估2026 EPS 0.5元(P/E 31.2倍)。",
            "key_points": ["收盤15.6元接近52週低點14.9元，估EPS 0.5元"]
        }
    },
    {
        "stock_id": "6154", "stock_name": "順發", "main_industry": "3C消費通路",
        "sub_industries": ["3C消費通路", "3C零售通路"],
        "theme_tags": ["11月營收年減2.7%", "今年股價漲3.4%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶產業報告-3C消費通路", "category_mentioned": "3C零售通路"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶產業報告-1222(萬寶晚報贈品).pdf",
            "title": "11月營收年減2.7%/月減1.8%，收13.65元估EPS 1.0元",
            "close_price": 13.65, "est_eps": 1.0, "est_pe": 13.7,
            "content": "順發(6154)12/22收13.65元，近5日漲3.41%(今年漲3.4%優於同業零售)；11月營收月減1.8%、年減2.7%，近5日外資微買2張。萬寶估2026 EPS 1.0元(P/E 13.7倍)。",
            "key_points": ["11月營收年減2.7%/月減1.8%，估EPS 1.0元(P/E 13.7倍)"]
        }
    },
    {
        "stock_id": "6281", "stock_name": "全國電", "main_industry": "3C消費通路",
        "sub_industries": ["3C消費通路", "3C零售通路"],
        "theme_tags": ["11月營收月增1.4%/年減2.8%", "今年股價跌18%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶產業報告-3C消費通路", "category_mentioned": "3C零售通路"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶產業報告-1222(萬寶晚報贈品).pdf",
            "title": "11月營收月增1.4%/年減2.8%，收48.75元估EPS 4.0元",
            "close_price": 48.75, "est_eps": 4.0, "est_pe": 12.2,
            "content": "全國電(6281)12/22收48.75元，近5日漲1.46%(今年跌18.0%)；11月營收月增1.4%、年減2.8%，近5日外資微買17張。萬寶估2026 EPS 4.0元(P/E 12.2倍)。",
            "key_points": ["11月營收月增1.4%/年減2.8%，估EPS 4.0元(P/E 12.2倍)"]
        }
    },
]

# 2026-12-22 萬寶晚報 重點個股解析
stocks_1222_evening = [
    # ================= 華山論劍 & 精選圖表：20檔資金轉進中小族群股 (p.2-3) =================
    {
        "stock_id": "3529", "stock_name": "力旺", "main_industry": "半導體與設備檢測",
        "sub_industries": ["IP矽智財", "PQC題材"],
        "theme_tags": ["PQC題材", "股價突破4,000超越聯發科", "12月飆96%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-精選圖表", "category_mentioned": "PQC題材"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "大漲210元收4,025元突破四千關！超越聯發科、法人單日買22.36億居上櫃第1",
            "close_price": 4025.0, "est_eps": 34.0, "est_pe": 118.4,
            "content": "力旺(3529)12/22大漲210元收4,025元，正式突破四千元大關並超越聯發科(12月累計飆漲96%)；三大法人單日買超555張(+22.36億元)居上櫃金額第1。前11月累計營收年增19.6%，萬寶估2026/2027 EPS分別為34元、41元。",
            "key_points": ["收4,025元超越聯發科，12月狂飆96%", "估2026/2027 EPS 34元/41元，前11月累計+19.6%"]
        }
    },
    {
        "stock_id": "6526", "stock_name": "達發", "main_industry": "半導體與設備檢測",
        "sub_industries": ["網通IC", "PQC題材"],
        "theme_tags": ["PQC題材", "12/22漲停收925元", "法人買超上市金額第2"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-精選圖表", "category_mentioned": "PQC題材"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "PQC設備放量題材續強漲停收925元(12月+35%)！法人買超15.33億",
            "close_price": 925.0, "est_eps": 22.0, "est_pe": 42.0,
            "content": "達發(6526)受惠PQC帶動網通設備放量題材，12/22強鎖漲停收925元(12月漲35%)，三大法人買超1,658張(+15.33億元)居上市金額第2；前11月累計營收年增20.9%，估2026/2027 EPS 22元/28元。",
            "key_points": ["漲停收925元(12月+35%)，法人買15.33億", "估2026/2027 EPS 22元/28元，前11月+20.9%"]
        }
    },
    {
        "stock_id": "8272", "stock_name": "全景軟體", "main_industry": "綜合資訊軟體服務",
        "sub_industries": ["資安軟體", "PQC題材"],
        "theme_tags": ["PQC題材", "12月飆144%精選表第1"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-精選圖表", "category_mentioned": "PQC題材"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "12月飆漲144%居20檔精選中小股之冠！收200.5元",
            "close_price": 200.5, "est_eps": 4.4, "est_pe": 45.6,
            "content": "全景軟體(8272)列名萬寶12/22「20檔資金轉進青睞的中小族群股」PQC題材，收200.5元、12月狂飆144%居冠；前11月累計營收年增2%，估2026/2027 EPS 4.4元/4.7元。",
            "key_points": ["12月狂飆144%居20檔中小股之冠", "估2026/2027 EPS 4.4元/4.7元"]
        }
    },
    {
        "stock_id": "6263", "stock_name": "普萊德", "main_industry": "網通/電信與光通訊",
        "sub_industries": ["網通設備", "PQC題材"],
        "theme_tags": ["PQC題材", "12月漲50%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-精選圖表", "category_mentioned": "PQC題材"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "PQC題材推升12月漲50%收218元，估2026/2027 EPS 9.2/10.8元",
            "close_price": 218.0, "est_eps": 9.2, "est_pe": 23.7,
            "content": "普萊德(6263)列入精選20檔PQC中小股，12/22收218元、12月漲50%；前11月累計營收年增9.7%，估2026/2027 EPS 9.2元/10.8元。",
            "key_points": ["12月漲50%收218元，前11月營收+9.7%", "估2026/2027 EPS 9.2元/10.8元"]
        }
    },
    {
        "stock_id": "7765", "stock_name": "中華資安", "main_industry": "綜合資訊軟體服務",
        "sub_industries": ["資安服務", "PQC題材"],
        "theme_tags": ["PQC題材", "12月飆99%", "攜中保科合資保華資安"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-精選圖表 / 今晚爆個股", "category_mentioned": "PQC題材"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "12月飆99%收614元！估2026/2027 EPS 11.8/13.7元，合資保華資安3年營收增逾10倍",
            "close_price": 614.0, "est_eps": 11.8, "est_pe": 52.0,
            "content": "中華資安(7765)列名精選20檔PQC題材股，12/22收614元、12月飆99%，前11月累計營收+20.9%，估2026/2027 EPS 11.8元/13.7元。另與中保科(75%/25%)合資之保華資安，營收由2022年1,000萬元增至去年1.1億元，今年前三季已逼近去年全年。",
            "key_points": ["12月飆99%收614元，前11月累計+20.9%", "估2026/2027 EPS 11.8元/13.7元"]
        }
    },
    {
        "stock_id": "7714", "stock_name": "創泓科技", "main_industry": "綜合資訊軟體服務",
        "sub_industries": ["資安整合", "PQC題材"],
        "theme_tags": ["PQC題材", "11月自結EPS 1.25元/純益年增134%", "12月飆87%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "PQC題材"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "11月自結EPS 1.25元(純益年增134%)！12/22大漲7.66%收253元",
            "close_price": 253.0, "est_eps": 10.0, "est_pe": 25.3,
            "content": "創泓科技(7714)12/22逆勢大漲7.66%收253元(量4,868張，12月飆87%)。公告11月自結歸屬母公司純益2,627萬元(+134%)、EPS 1.25元(遠優於去年同期0.53元)；前11月累計營收+30.4%，估2026/2027 EPS 10元/12元(P/E 25倍)。",
            "key_points": ["11月自結純益2,627萬(+134%)、EPS 1.25元", "12月飆87%，估2026/2027 EPS 10元/12元"]
        }
    },
    {
        "stock_id": "8299", "stock_name": "群聯", "main_industry": "半導體與設備檢測",
        "sub_industries": ["NAND控制IC", "PQC題材"],
        "theme_tags": ["PQC題材", "累計營收年增301%", "上櫃法人買超金額第2"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-精選圖表", "category_mentioned": "PQC題材"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "累計營收狂增301%！法人單日買超11.65億居上櫃第2，估2026 EPS 450元",
            "close_price": 1600.0, "est_eps": 450.0, "est_pe": 3.6,
            "content": "群聯(8299)12/22收1,600元(12月-8%)，三大法人買超728張(+11.65億元)居上櫃金額第2。前11月累計營收年增301%為精選20檔之冠；萬寶表列估2026/2027 EPS分別為450元/365元。",
            "key_points": ["前11月累計營收+301%，法人單日買11.65億", "估2026/2027 EPS 450元/365元"]
        }
    },
    {
        "stock_id": "2374", "stock_name": "佳能", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["機器人", "光學模組"],
        "theme_tags": ["機器人概念", "12月漲39%", "前11月營收+35%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-精選圖表", "category_mentioned": "機器人"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "機器人題材點火12月漲39%收64元，前11月營收+35%",
            "close_price": 64.0, "est_eps": 3.6, "est_pe": 17.8,
            "content": "佳能(2374)列名精選20檔機器人族群，12/22收64元、12月漲39%；前11月累計營收+35%，估2026/2027 EPS 3.6元/4.2元。",
            "key_points": ["12月漲39%收64元，估2026/2027 EPS 3.6元/4.2元"]
        }
    },
    {
        "stock_id": "7750", "stock_name": "新代", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["機器人", "工具機控制器"],
        "theme_tags": ["機器人概念", "12/22千金股唯一漲停", "前11月營收+110%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-精選圖表 / 華山論劍", "category_mentioned": "機器人"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "千金股唯一漲停收1,790元(12月+39%)！前11月累計營收狂增110%",
            "close_price": 1790.0, "est_eps": 88.0, "est_pe": 20.3,
            "content": "新代(7750)12/22成為台股千金股中唯一亮燈漲停個股，收1,790元(12月漲39%)，主動ETF單日加碼151張；前11月累計營收大增110%，估2026/2027 EPS高達88元/100元。",
            "key_points": ["12/22千金股唯一漲停收1,790元，主動ETF買151張", "前11月+110%，估2026/2027 EPS 88元/100元"]
        }
    },
    {
        "stock_id": "2233", "stock_name": "宇隆", "main_industry": "汽車與車用零組件",
        "sub_industries": ["機器人", "精密金屬加工"],
        "theme_tags": ["機器人概念", "12月漲31%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-精選圖表", "category_mentioned": "機器人"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "機器人族群續強12月漲31%收123元，估2026/2027 EPS 5/6元",
            "close_price": 123.0, "est_eps": 5.0, "est_pe": 24.6,
            "content": "宇隆(2233)列入精選20檔機器人概念股，12/22收123元、12月漲31%；前11月累計營收+4.3%，估2026/2027 EPS 5元/6元。",
            "key_points": ["12月漲31%收123元，估2026/2027 EPS 5元/6元"]
        }
    },
    {
        "stock_id": "1597", "stock_name": "直得", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["機器人", "線性滑軌"],
        "theme_tags": ["機器人概念", "前11月營收+45.7%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-精選圖表", "category_mentioned": "機器人"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "前11月營收+45.7%！12月漲28%收135.5元",
            "close_price": 135.5, "est_eps": 2.5, "est_pe": 54.2,
            "content": "直得(1597)列入精選20檔機器人股，12/22收135.5元、12月漲28%；前11月累計營收+45.7%，估2026/2027 EPS 2.5元/3.3元。",
            "key_points": ["前11月營收+45.7%，估2026/2027 EPS 2.5元/3.3元"]
        }
    },
    {
        "stock_id": "2049", "stock_name": "上銀", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["機器人", "傳動元件"],
        "theme_tags": ["機器人概念", "大漲28.5元收411元", "法人連買上市金額第6"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-精選圖表 / 華山論劍", "category_mentioned": "機器人"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "再大漲28.5元收411元(12月+37%)！法人單日買11.04億",
            "close_price": 411.0, "est_eps": 10.2, "est_pe": 40.3,
            "content": "上銀(2049)12/22續強大漲28.5元收411元(12月漲37%)，三大法人買超2,687張(+11.04億元)居上市金額第6；前11月累計營收+25.9%，估2026/2027 EPS 10.2元/14元。",
            "key_points": ["大漲28.5元收411元，法人買11.04億", "前11月+25.9%，估2026/2027 EPS 10.2元/14元"]
        }
    },
    {
        "stock_id": "4583", "stock_name": "台灣精銳", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["機器人", "精密減速機"],
        "theme_tags": ["機器人概念", "前11月營收+17.7%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-精選圖表", "category_mentioned": "機器人"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "12月漲17%收435元，估2026/2027 EPS 14/15.5元",
            "close_price": 435.0, "est_eps": 14.0, "est_pe": 31.1,
            "content": "台灣精銳(4583)列入精選20檔機器人股，12/22收435元、12月漲17%；前11月累計營收+17.7%，估2026/2027 EPS 14元/15.5元。",
            "key_points": ["12月漲17%收435元，估2026/2027 EPS 14元/15.5元"]
        }
    },
    {
        "stock_id": "4174", "stock_name": "浩鼎", "main_industry": "生技醫療與保健",
        "sub_industries": ["生技新藥"],
        "theme_tags": ["生技漲停領頭", "12月飆102%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-精選圖表 / 華山論劍", "category_mentioned": "生技醫療"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "12/22漲停帶動生技族群！收132.5元(12月飆102%)，明年拚轉盈EPS 5元",
            "close_price": 132.5, "est_eps": -8.6, "est_pe": None,
            "content": "浩鼎(4174)12/22亮燈漲停收132.5元(12月飆漲102%)，帶動同集團中裕大量換手漲停。前11月累計營收-25.4%，萬寶表列估2026 EPS -8.6元、2027轉盈至5元。",
            "key_points": ["漲停收132.5元(12月+102%)，估2027轉盈EPS 5元"]
        }
    },
    {
        "stock_id": "4147", "stock_name": "中裕", "main_industry": "生技醫療與保健",
        "sub_industries": ["生技新藥"],
        "theme_tags": ["12/22大量換手漲停", "上櫃法人買超張數第2"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-精選圖表 / 華山論劍", "category_mentioned": "生技醫療"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "浩鼎集團齊揚大量換手漲停收69.8元！法人買2,374張居上櫃第2",
            "close_price": 69.8, "est_eps": -0.5, "est_pe": None,
            "content": "中裕(4147)受同集團浩鼎漲停激勵，12/22大量換手拉漲停收69.8元(12月漲30%)，三大法人買超2,374張(+1.66億元)居上櫃張數第2。前11月累計營收+11.5%，估2026 EPS -0.5元、2027轉盈3元。",
            "key_points": ["大量換手漲停收69.8元，法人買2,374張", "估2027轉盈EPS 3元"]
        }
    },
    {
        "stock_id": "4726", "stock_name": "永昕", "main_industry": "生技醫療與保健",
        "sub_industries": ["CDMO"],
        "theme_tags": ["生技醫療", "前11月營收+51.5%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-精選圖表", "category_mentioned": "生技醫療"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "前11月累計營收+51.5%！收22.7元(12月+15%)",
            "close_price": 22.7, "est_eps": -1.5, "est_pe": None,
            "content": "永昕(4726)列入精選20檔生技醫療股，12/22收22.7元(12月漲15%)，前11月累計營收+51.5%，估2026/2027 EPS -1.5元/-0.4元。",
            "key_points": ["前11月累計營收+51.5%，虧損預期收斂"]
        }
    },
    {
        "stock_id": "6569", "stock_name": "醫揚", "main_industry": "生技醫療與保健",
        "sub_industries": ["醫療電子"],
        "theme_tags": ["生技醫療", "前11月營收+8.3%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-精選圖表", "category_mentioned": "生技醫療"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "收78.9元(12月+10%)，估2026/2027 EPS 4/2.7元",
            "close_price": 78.9, "est_eps": 4.0, "est_pe": 19.7,
            "content": "醫揚(6569)列入精選20檔生技醫療股，12/22收78.9元(12月漲10%)，前11月累計營收+8.3%，估2026/2027 EPS 4元/2.7元。",
            "key_points": ["估2026/2027 EPS 4元/2.7元"]
        }
    },
    {
        "stock_id": "6550", "stock_name": "北極星藥業-KY", "main_industry": "生技醫療與保健",
        "sub_industries": ["生技新藥"],
        "theme_tags": ["生技醫療", "12月飆72%", "前11月營收+46.4%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-精選圖表", "category_mentioned": "生技醫療"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "12月飆72%收19元，前11月累計營收+46.4%",
            "close_price": 19.0, "est_eps": -4.0, "est_pe": None,
            "content": "北極星藥業-KY(6550)列入精選20檔生技醫療股，12/22收19元(12月漲72%)，前11月累計營收+46.4%，估2026/2027 EPS -4元/-3元。",
            "key_points": ["12月漲72%，前11月營收+46.4%"]
        }
    },
    {
        "stock_id": "4198", "stock_name": "欣大健康", "main_industry": "生技醫療與保健",
        "sub_industries": ["生技醫療"],
        "theme_tags": ["生技醫療", "12月飆113%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-精選圖表", "category_mentioned": "生技醫療"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "12月飆113%收101.5元！",
            "close_price": 101.5, "est_eps": -1.5, "est_pe": None,
            "content": "欣大健康(4198)列入精選20檔生技醫療股，12/22收101.5元、12月狂飆113%；前11月累計營收-6.1%，估2026/2027 EPS -1.5元/-1.3元。",
            "key_points": ["12月飆漲113%收101.5元"]
        }
    },
    {
        "stock_id": "6767", "stock_name": "台微醫", "main_industry": "生技醫療與保健",
        "sub_industries": ["醫材"],
        "theme_tags": ["生技醫療", "12月漲22%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-精選圖表", "category_mentioned": "生技醫療"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "收24.8元(12月+22%)，2027拚損益兩平",
            "close_price": 24.8, "est_eps": -0.1, "est_pe": None,
            "content": "台微醫(6767)列入精選20檔生技醫療股，12/22收24.8元(12月漲22%)，前11月累計營收+7.9%，估2026/2027 EPS -0.1元/0元。",
            "key_points": ["前11月+7.9%，估2027損益兩平"]
        }
    },

    # ================= 今晚產業新聞：功率半導體安世轉單效應 (p.4) =================
    {
        "stock_id": "5425", "stock_name": "台半", "main_industry": "半導體與設備檢測",
        "sub_industries": ["功率半導體"],
        "theme_tags": ["安世轉單效應", "車用二極體"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚產業新聞", "category_mentioned": "功率半導體"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "安世轉單B/B約1.3！法人估明年業績成長10%至15%",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "安世半導體轉單效應發酵，加上英飛凌/意法轉攻AI釋出車用市場。台半(5425)訂單出貨比(B/B)約1.3，明年Q1客戶訂單續增溫，法人估明年業績成長10%-15%。",
            "key_points": ["訂單出貨比約1.3，估明年業績成長10%-15%"]
        }
    },
    {
        "stock_id": "2481", "stock_name": "強茂", "main_industry": "半導體與設備檢測",
        "sub_industries": ["功率半導體"],
        "theme_tags": ["安世轉單效應", "MOSFET長線目標"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚產業新聞", "category_mentioned": "功率半導體"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "產品與安世重疊度達7成！力拚2030年MOSFET年營收5億美元",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "強茂(2481)受惠安世轉單效應，產品與安世重疊度達七成，並力拚2030年MOSFET年營收達5億美元。",
            "key_points": ["產品與安世重疊度7成，2030目標MOSFET年收5億美元"]
        }
    },
    {
        "stock_id": "3675", "stock_name": "德微", "main_industry": "半導體與設備檢測",
        "sub_industries": ["功率半導體"],
        "theme_tags": ["安世轉單效應", "產能利用率走向滿載"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚產業新聞", "category_mentioned": "功率半導體"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "美商母公司助陣搶安世轉單，產能利用率走向滿載",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "德微(3675)受惠安世轉單效應，加上美商母公司助陣，產能利用率走向滿載。",
            "key_points": ["美商母公司助陣，產能利用率邁向滿載"]
        }
    },

    # ================= 今晚爆個股 (p.4-9，共 22 檔，創泓科技已列上方) =================
    {
        "stock_id": "2345", "stock_name": "智邦", "main_industry": "網通/電信與光通訊",
        "sub_industries": ["網通交換器", "AI網通"],
        "theme_tags": ["誤列美實體清單澄清潔白", "大摩維持加碼目標價2,250元"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "網通交換器"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "遭美實體清單誤列別名跌停1,660元！大摩稱影響可控維持加碼/目標2,250元",
            "close_price": 1660.0, "est_eps": 88.0, "est_pe": 18.9,
            "content": "美商務部18日新增47家實體至實體清單，智邦(2345)意外被誤列為福運全球物流別名之一，12/22打入跌停(-9.78%)收1,660元(量6,278張)。公司澄清無股權/管理/控制關係，已終止租賃與報關合約並委美律師申請更正。大摩認為影響可控、明年交換器需求續強，維持加碼與目標價2,250元。估2026 EPS 88元(P/E 19倍)。",
            "key_points": ["誤列實體清單已終止合約並申請更正，營運不受影響", "大摩維持加碼目標價2,250元，估EPS 88元(P/E 19倍)"]
        }
    },
    {
        "stock_id": "3189", "stock_name": "景碩", "main_industry": "PCB/MB產業",
        "sub_industries": ["ABF載板"],
        "theme_tags": ["資本支出再增146.5億", "ABF擴產延至2030"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "ABF載板"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "再通過146.5億資本支出(今年累計1,175.5億)！ABF擴產延續至2030年",
            "close_price": 393.5, "est_eps": 14.0, "est_pe": 28.1,
            "content": "景碩(3189)12/22跌8.70%收393.5元(量19,860張)。董事會再通過新增資本支出146.5億元(今年累計公告達1,175.5億)，未來三年每年資本支出逾200億全數擴充ABF載板，目標2027年產能擴25%，此後每年擴20%-30%至2030年。同業欣興明年資本預算亦加碼至約891億。估EPS 14元(P/E 28倍)。",
            "key_points": ["再核准146.5億擴產ABF，今年累計公告1,175.5億", "2027擴產25%，估EPS 14元(P/E 28倍)"]
        }
    },
    {
        "stock_id": "3081", "stock_name": "聯亞", "main_industry": "網通/電信與光通訊",
        "sub_industries": ["矽光子", "CW雷射磊晶片"],
        "theme_tags": ["11月自結EPS 2.31元/純益+320%", "800G/1.6T拉貨"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "CW雷射磊晶片"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "11月自結EPS 2.31元(純益年增320%)！新增北美CSP客戶帶動CW雷射",
            "close_price": 1490.0, "est_eps": 21.0, "est_pe": 71.0,
            "content": "聯亞(3081)12/22跌5.70%收1,490元(量4,813張)。公告11月自結稅後純益2.35億元(+320%)、EPS 2.31元，單月即達Q3近四成；受惠800G/1.6T光收發模組需求增與後段擴產順利，70mW/100mW CW雷射出貨攀升，且新增北美CSP客戶。估EPS 21元(P/E 71倍)。",
            "key_points": ["11月自結純益2.35億(+320%)、EPS 2.31元", "新增北美CSP客戶，CW雷射出貨看升"]
        }
    },
    {
        "stock_id": "2449", "stock_name": "京元電子", "main_industry": "半導體與設備檢測",
        "sub_industries": ["IC測試", "AI測試"],
        "theme_tags": ["Rubin測試與預燒", "資本支出500億", "明年Q2毛利率估站4成"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "IC測試"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "今年Capex衝500億＋攜輝達美廠擴產！明年Q2起毛利率估站穩4成",
            "close_price": 170.0, "est_eps": 8.0, "est_pe": 21.3,
            "content": "京元電子(2449)12/22跌3.41%收170元(量14,635張)。受惠輝達Rubin放量及雲端大廠自研ASIC，測試時間延長帶動量價齊揚。今年資本支出提高至500億元，頭份/楊梅廠陸續投產，並與輝達簽預付款協議於美國建測試產能；法人估明年Q2起毛利率站穩4成。估EPS 8元(P/E 21倍)。",
            "key_points": ["與輝達簽預付款協議赴美擴測試產能，Capex 500億", "明年Q2起毛利率拚站穩4成，估EPS 8元"]
        }
    },
    {
        "stock_id": "3167", "stock_name": "大量", "main_industry": "半導體與設備檢測",
        "sub_industries": ["PCB設備", "半導體設備"],
        "theme_tags": ["半導體設備B/B大於3", "11月純益年增417.85%", "CPO整合機"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "半導體設備"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "產能滿載至明年H2、半導體B/B>3！11月自結純益+417.85%",
            "close_price": 525.0, "est_eps": 31.5, "est_pe": 16.7,
            "content": "大量(3167)12/22跌5.58%收525元(量4,322張)。法說表示集團B/B>1滿載至2027 H2，半導體設備B/B>3能見度直達2028-2029年(明年占營收5-10%)；子公司大量先進智慧拚明年Q3上櫃，與美系大廠開發之CPO整合機同步量產。前三季EPS 19.24元，11月自結純益3.38億(+417.85%)。估EPS 31.5元(P/E 17倍)。",
            "key_points": ["半導體設備B/B>3能見度至2028-2029年", "11月自結純益3.38億(+417.85%)，估EPS 31.5元"]
        }
    },
    {
        "stock_id": "1326", "stock_name": "台化", "main_industry": "傳產製造、營建航運與利基消費",
        "sub_industries": ["塑化轉型", "第三代半導體材料"],
        "theme_tags": ["8吋SiC晶圓2027送樣", "12吋SiC散熱晶圓"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "第三代半導體材料"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "林口SiC工廠首度公開！6/8吋2027送樣先攻EV、跨12吋AI散熱晶圓",
            "close_price": 58.3, "est_eps": 4.0, "est_pe": 14.6,
            "content": "台化(1326)12/22跌2.35%收58.3元(量8,753張)。首度公開林口碳化矽晶圓試驗工廠，6吋/8吋SiC達功率晶片規格預計2027送樣(先攻EV、再進AI 800V HVDC)，另開發12吋SiC散熱晶圓瞄準先進封裝與載板，屬非紅供應鏈。估EPS 4元(P/E 15倍)。",
            "key_points": ["6/8吋SiC 2027送樣，另開發12吋先進封裝散熱晶圓", "估2026 EPS 4元(P/E 15倍)"]
        }
    },
    {
        "stock_id": "6446", "stock_name": "藥華藥", "main_industry": "生技醫療與保健",
        "sub_industries": ["新藥研發", "癌症免疫療法"],
        "theme_tags": ["取得百奧賽圖奈米抗體授權", "上市法人買超金額第3"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "癌症免疫療法"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "攜百奧賽圖奪奈米抗體全球授權！法人單日買15.26億漲2.71%",
            "close_price": 1325.0, "est_eps": 26.0, "est_pe": 51.0,
            "content": "藥華藥(6446)12/22逆勢漲2.71%收1,325元(量2,781張)，三大法人買超1,152張(+15.26億元)居上市金額第3。宣布與百奧賽圖簽授權合約，取得全人源奈米抗體全球專屬授權開發癌症免疫療法，有機會短期推進一期臨床。估EPS 26元(P/E 51倍)。",
            "key_points": ["取得百奧賽圖奈米抗體全球授權，進攻癌症免疫療法", "三大法人買超15.26億元，估EPS 26元"]
        }
    },
    {
        "stock_id": "6533", "stock_name": "晶心科", "main_industry": "半導體與設備檢測",
        "sub_industries": ["RISC-V IP"],
        "theme_tags": ["打入虹光多功能印表機ASIC", "營收年增32.6%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "RISC-V IP"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "虹光印表機ASIC採用RISC-V IP！累計營收年增32.6%",
            "close_price": 248.5, "est_eps": -6.0, "est_pe": None,
            "content": "晶心科(6533)12/22微跌0.40%收248.5元(量1,864張)。宣布虹光多功能印表機ASIC採用其RISC-V處理器IP(整合Linux A45MP多核與N25F嵌入式處理器)，累計營收年增32.60%，估2026 EPS -6元。",
            "key_points": ["虹光ASIC導入A45MP/N25F RISC-V IP", "累計營收+32.6%，估EPS -6元"]
        }
    },
    {
        "stock_id": "4971", "stock_name": "IET-KY", "main_industry": "半導體與設備檢測",
        "sub_industries": ["化合物半導體", "InP磷化銦"],
        "theme_tags": ["InP供不應求僅滿足1/3", "美國晶片法補助已核准"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "InP磷化銦"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "InP僅滿足1/3需求、美晶片法補助核准！估明年營收+15%~20%",
            "close_price": 285.5, "est_eps": 4.5, "est_pe": 63.4,
            "content": "IET-KY(4971)12/22收285.5元(-0.17%)。法說指出磷化銦(InP)基板與磊晶仍嚴重供不應求(僅滿足1/3需求)，估2027營收年增15%-20%；美晶片法補助已核准最快明年1月初宣布。前三季EPS 3.58元(去年同期0.09元)，前11月營收11.52億(+18.8%)已超去年全年。估EPS 4.5元(P/E 63倍)。",
            "key_points": ["InP供不應求僅滿足1/3，美晶片法補助已核准", "前三季EPS 3.58元，明年營收估+15%-20%"]
        }
    },
    {
        "stock_id": "1560", "stock_name": "中砂", "main_industry": "半導體與設備檢測",
        "sub_industries": ["鑽石碟", "再生晶圓"],
        "theme_tags": ["鑽石碟明年底月產能上修至11萬顆", "面板級封裝送樣"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "鑽石碟"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "鑽石碟擴產再上修(明年底11萬顆)！前三季EPS 10.35元已超去年全年",
            "close_price": None, "est_eps": 14.4, "est_pe": 42.0,
            "content": "中砂(1560)法說指出先進封裝CMP層數增至3-6層，封測業者主動洽詢鑽石碟、面板級封裝陸續送樣；減薄砂輪進入最後驗證(單價為鑽石碟15倍)。鑽石碟月產能今年底8萬顆、明年底由9.5萬上修至11萬顆；前三季EPS 10.35元超去年全年。估EPS 14.4元(P/E 42倍)。",
            "key_points": ["明年底鑽石碟月產能上修至11萬顆，減薄砂輪單價高15倍", "前三季EPS 10.35元，估全年EPS 14.4元"]
        }
    },
    {
        "stock_id": "6282", "stock_name": "康舒", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["電源供應器", "燃料電池電源"],
        "theme_tags": ["11月營收創高43.52億", "燃料電池客戶升至2成+", "100kW機架電源明年H2量產"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "電源供應器"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "11月營收創高43.52億(+35.9%)！全年衝400億、燃料電池占比破2成",
            "close_price": None, "est_eps": 1.0, "est_pe": 34.0,
            "content": "康舒(6282)11月營收43.52億元(月增26.02%、年增35.92%)創單月新高，企業用電源占66%；前11月367.07億(+29.39%)全年拚破400億。燃料電池客戶占比由近1成升至2成以上；33kW AI電源已量產，25kW與100kW機架式電源明年Q1送樣、H2量產。估EPS 1元(P/E 34倍)。",
            "key_points": ["11月營收43.52億創高，燃料電池占比升破2成", "33kW量產、100kW機架電源明年H2量產"]
        }
    },
    {
        "stock_id": "1795", "stock_name": "美時", "main_industry": "生技醫療與保健",
        "sub_industries": ["學名藥", "癌症新藥授權"],
        "theme_tags": ["取得肺癌靶向藥泰越菲授權", "潛在價值4,000萬美元"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "癌症新藥授權"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "取得第三代肺癌靶向藥adonertinib泰越菲三國權利，潛在價值4,000萬美元",
            "close_price": None, "est_eps": 5.0, "est_pe": 36.0,
            "content": "美時(1795)與正大豐海製藥及創特醫藥簽約，取得第三代肺癌標靶新藥adonertinib於泰/越/菲藥證申請與商業化權利(潛在價值4,000萬美元)，三國EGFR-TKI年銷售逾1.85億美元。估EPS 5元(P/E 36倍)。",
            "key_points": ["取得泰越菲三國肺癌標靶藥授權，潛在價值4,000萬美元"]
        }
    },
    {
        "stock_id": "5434", "stock_name": "崇越", "main_industry": "半導體與設備檢測",
        "sub_industries": ["半導體材料通路", "環保工程"],
        "theme_tags": ["Q3單季EPS首破10元", "前三季25.19元超去年全年"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "半導體材料通路"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "Q3單季EPS 10.39元創新高！前三季25.19元超去年全年，估P/E僅12倍",
            "close_price": None, "est_eps": 35.0, "est_pe": 12.0,
            "content": "崇越(5434)受惠AI先進製程材料與環保工程認列，Q3營收236.7億(+34.9%)、淨利20.2億(+82.8%)、EPS 10.39元四大指標創高；前三季EPS 25.19元已超越去年全年21.81元。積極導入熱界面材料、石英布等先進封裝材料，工程能源Q3季增48%。估EPS 35元(P/E 12倍)。",
            "key_points": ["Q3 EPS 10.39元創高、前三季25.19元超去年全年", "估EPS 35元(P/E僅12倍)"]
        }
    },
    {
        "stock_id": "6432", "stock_name": "今展科", "main_industry": "被動元件產業",
        "sub_industries": ["電感元件", "感測器"],
        "theme_tags": ["AI伺服器高電流電感", "TMR感測器搶磁軸鍵盤"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "電感元件"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "布局高階供電/半導體整合與TMR磁軸鍵盤，前三季EPS 1.66元",
            "close_price": None, "est_eps": 2.0, "est_pe": 21.0,
            "content": "今展科(6432)明年鎖定高階供電及半導體整合，評估伺服器高電流電感、多相供電雙繞組電感，並以TMR感測器攻磁軸鍵盤與高階滑鼠。前三季營收9.03億(+5.7%)、毛利率22%、EPS 1.66元。估EPS 2元(P/E 21倍)。",
            "key_points": ["評估AI伺服器電感，TMR感測器切入磁軸鍵盤", "前三季EPS 1.66元，估全年EPS 2元"]
        }
    },
    {
        "stock_id": "3563", "stock_name": "牧德", "main_industry": "PCB/MB產業",
        "sub_industries": ["AOI檢測設備", "半導體檢測"],
        "theme_tags": ["明年半導體/載板營收拚增8倍", "交期拉長至8個月"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "AOI檢測設備"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "明年半導體與載板營收拚增8倍(占比衝25-30%)！設備交期拉長至8個月",
            "close_price": None, "est_eps": 22.0, "est_pe": 27.0,
            "content": "牧德(3563)法說指明年將爆發成長，高階PCB/載板與高速光通訊檢測推進，設備交期由4-6個月拉長至8個月；半導體與載板相關營收拚年增8倍(占比由個位數升至25-30%)，明年Q2前推出8項新品，人均產值目標2,000萬。估EPS 22元(P/E 27倍)。",
            "key_points": ["半導體與載板營收明年拚增8倍、交期拉至8個月", "估EPS 22元(P/E 27倍)"]
        }
    },
    {
        "stock_id": "3213", "stock_name": "茂訊", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["強固電腦", "衛星航太"],
        "theme_tags": ["攜TASA跨足衛星航太", "強固電腦能見度3-5年"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "強固電腦"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "攜手國家太空中心攻衛星航太！前11月破33.3億創高、估P/E僅9倍",
            "close_price": None, "est_eps": 13.0, "est_pe": 9.0,
            "content": "茂訊(3213)法說指今年正式跨足衛星航太並攜手國家太空中心(TASA)合作、爭取AS9100D認證；強固電腦能見度3-5年並切入無人機客製控制周邊。明年規劃2億擴充SMT產能。前11月營收破33.3億創高、前三季EPS 9.54元。估EPS 13元(P/E僅9倍)。",
            "key_points": ["跨足TASA衛星航太與無人機，能見度3-5年", "前11月破33.3億創高，估EPS 13元(P/E 9倍)"]
        }
    },
    {
        "stock_id": "7823", "stock_name": "奧義賽博-KY創", "main_industry": "綜合資訊軟體服務",
        "sub_industries": ["AI資安", "無人機反制"],
        "theme_tags": ["AI代理人資安12月出貨", "毛利率8成以上"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "AI資安"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "AI代理人資安與無人機反制12月出貨！毛利率維持8成以上",
            "close_price": None, "est_eps": -1.6, "est_pe": None,
            "content": "奧義賽博-KY創(7823)法說指AI代理人資安與無人機反制系統均於12月出貨，日本市場明年拚延續倍數成長；明年Q1推出AI資安鑑識專家，大型企業客戶逾400家、25家銀行採用，毛利率維持8成以上。累計營收+5.52%，估EPS -1.6元。",
            "key_points": ["AI代理人資安與無人機反制12月出貨，毛利率>80%"]
        }
    },
    {
        "stock_id": "5227", "stock_name": "立凱-KY", "main_industry": "綠能基建、重電與特殊材料",
        "sub_industries": ["鋰鐵電池材料"],
        "theme_tags": ["非中供應鏈", "台南廠明年3月試運行"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "鋰鐵電池材料"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "攻非中鋰鐵電池材料！台南廠明年3月試運行、力拚2028損益兩平",
            "close_price": None, "est_eps": -5.6, "est_pe": None,
            "content": "立凱-KY(5227)受惠美AI資料中心與儲能非中材料需求，台南廠首期年產2.5萬噸明年3月試運行(法人估年貢獻17億)，2027/2028持續擴產拚2028損益兩平；北美合資投入12億在台建逾1萬噸正極線2027量產。累計營收年減79.13%，估EPS -5.6元。",
            "key_points": ["非中鋰鐵電池台南廠明年3月試運行，年產2.5萬噸"]
        }
    },
    {
        "stock_id": "6589", "stock_name": "台康生技", "main_industry": "生技醫療與保健",
        "sub_industries": ["生物相似藥"],
        "theme_tags": ["Sandoz提交EG12014美藥證申覆", "累計營收+79.33%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "生物相似藥"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "夥伴Sandoz向FDA提交乳癌相似藥EG12014申覆，累計營收+79.33%",
            "close_price": None, "est_eps": -1.5, "est_pe": None,
            "content": "台康生技(6589)公告授權夥伴Sandoz已於12/17向美國FDA提交乳癌生物相似藥EG12014藥證申覆審查，瞄準全球約69億美元市場商機。累計營收年增79.33%，估EPS -1.5元。",
            "key_points": ["Sandoz提交EG12014美國FDA申覆，瞄準69億美元市場"]
        }
    },
    {
        "stock_id": "3708", "stock_name": "上緯控股", "main_industry": "綠能基建、重電與特殊材料",
        "sub_industries": ["複材與電子材料", "無人機與機器人"],
        "theme_tags": ["BMI樹脂首條產線明年量產", "非紅四足機器人Q3出樣機"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "複材與電子材料"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "五大布局轉型！CCL上游BMI樹脂明年量產、累計營收+44.61%",
            "close_price": None, "est_eps": -1.0, "est_pe": None,
            "content": "上緯控股(3708)以高階電子材料、循環經濟、無人機/航太複材、AI機器人及併購五大方向轉型；CCL上游BMI樹脂首條產線一期明年量產，非紅四足機器人明年Q3推樣機，並力拚明年完成1項併購。前三季EPS -0.91元，累計營收+44.61%，估EPS -1元。",
            "key_points": ["BMI樹脂明年量產、非紅四足機器人明年Q3推樣機"]
        }
    },
    {
        "stock_id": "6243", "stock_name": "迅杰", "main_industry": "半導體與設備檢測",
        "sub_industries": ["IC設計", "無人機電子"],
        "theme_tags": ["獲日本大廠無人機委託開發", "2028 Q1拚交300架"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "無人機電子"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "奪日本大廠無人機開發案(後續萬台需求)！目標明年占營收逾1/3",
            "close_price": None, "est_eps": -2.1, "est_pe": None,
            "content": "迅杰(6243)取得日本大廠超輕量巡檢無人機委託開發案，目標2028 Q1出貨300架，後續具上萬台需求(合作3-5年)；電子調速器已完成研發，明年無人機及料件目標占營收逾1/3。嵌入式控制器打入輝達AI PC平台，Q3毛利率升至49%。估EPS -2.1元。",
            "key_points": ["日本大廠無人機案後續潛在萬台需求", "打入輝達AI PC平台，Q3毛利率49%"]
        }
    },
    {
        "stock_id": "1464", "stock_name": "得力", "main_industry": "傳產製造、營建航運與利基消費",
        "sub_industries": ["紡織布料"],
        "theme_tags": ["品牌客戶庫存健康", "前三季純益+118.25%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "紡織布料"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "前三季純益+118.25%！UA/UNIQLO/Adidas回溫、跨AI機能布料",
            "close_price": None, "est_eps": 0.7, "est_pe": 14.0,
            "content": "得力(1464)指UA/UNIQLO/Adidas等庫存健康且核心訂單成長，前三季純益2.17億(+118.25%)；明年拓展印度/澳洲/歐洲並切入AI產業機能性布料。估EPS 0.7元(P/E 14倍)。",
            "key_points": ["前三季純益2.17億(+118.25%)，切入AI機能性布料"]
        }
    },
    {
        "stock_id": "2535", "stock_name": "達欣工", "main_industry": "傳產製造、營建航運與利基消費",
        "sub_industries": ["半導體廠房工程"],
        "theme_tags": ["日本清水建設入股15%", "廠房工程占78%"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "半導體廠房工程"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "日本清水建設入股15%(約4萬張)！擴大半導體廠房工程合作，估P/E僅9倍",
            "close_price": None, "est_eps": 10.6, "est_pe": 9.0,
            "content": "達欣工(2535)宣布與日商清水建設策略結盟，清水建設取得15%股權(約4萬張)及1席董事，擴大半導體廠房工程合作(至9月底廠房工程占營收已達78%)。估EPS 10.6元(P/E 9倍)。",
            "key_points": ["清水建設入股15%，廠房工程占78%", "估EPS 10.6元(P/E 9倍)"]
        }
    },
    {
        "stock_id": "9917", "stock_name": "中保科", "main_industry": "綜合資訊軟體服務",
        "sub_industries": ["數位保全與資安"],
        "theme_tags": ["攜中華資安合資保華資安", "年化資安訂閱規模估逾百億"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "數位保全與資安"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "保華資安3年營收增逾10倍！27萬商務客拚資安訂閱，估EPS 7元",
            "close_price": None, "est_eps": 7.0, "est_pe": 15.0,
            "content": "中保科(9917)與中華資安合資保華資安(75%/25%)，營收3年由1,000萬增至去年1.1億。集團商務客27萬家，半數導入資安訂閱年化規模可逾百億；明年Q1推CARE VIEW智慧影像管理服務。估EPS 7元(P/E 15倍)。",
            "key_points": ["保華資安3年營收增10倍，明年Q1推智慧影像訂閱", "估EPS 7元(P/E 15倍)"]
        }
    },
    {
        "stock_id": "6165", "stock_name": "浪凡", "main_industry": "傳產製造、營建航運與利基消費",
        "sub_industries": ["文創娛樂", "直播平台"],
        "theme_tags": ["前三季EPS 3.04元", "規劃爭取線上運動彩券"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "直播平台"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "前三季EPS 3.04元穩健，規劃跨足線上運動彩券業務",
            "close_price": None, "est_eps": 4.0, "est_pe": 9.0,
            "content": "浪凡(6165)才藝秀場直播穩定貢獻，前三季EPS 3.04元(去年同期3.02元)；正拓展遊戲陪玩、微短劇並規劃合作爭取線上運動彩券業務。估EPS 4元(P/E 9倍)。",
            "key_points": ["前三季EPS 3.04元，規劃爭取線上運動彩券", "估EPS 4元(P/E 9倍)"]
        }
    },

    # ================= 興櫃搶先爆 & 包打聽快報 (p.9-10) =================
    {
        "stock_id": "3184", "stock_name": "微邦", "main_industry": "生技醫療與保健",
        "sub_industries": ["醫療器材", "呼吸治療"],
        "theme_tags": ["醫療事業占比升至48%", "在宅醫療商機"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-興櫃搶先爆", "category_mentioned": "呼吸治療"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "醫療營收占比近五成(48%)，緩釋型吸入噴霧器搶在宅急症商機",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "微邦(3184)緩釋型吸入噴霧器獲台灣精品獎及台/歐/澳/馬認證，醫療事業營收占比由2016年28%升至2025年48%，搶攻衛福部在宅急症照護及呼吸道旺季商機。",
            "key_points": ["醫療營收占比達48%，搶攻在宅醫療商機"]
        }
    },
    {
        "stock_id": "UNLISTED_超秦", "stock_name": "超秦", "main_industry": "傳產製造、營建航運與利基消費",
        "sub_industries": ["食品與民生消費", "新股掛牌"],
        "theme_tags": ["12/22啟動上市競拍底價23.48元", "明年1/8掛牌"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-包打聽快報", "category_mentioned": "新股掛牌"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "啟動上市競拍(底價23.48元/4,094張)，明年1/8掛牌",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "北台最大禽電宰場超秦12/22啟動上市前競價拍賣(4,094張、底價23.48元)，預計2027/1/8掛牌。去年營收39.90億(+11.14%)、EPS 4.02元；今年前三季31.07億、EPS 2.23元。",
            "key_points": ["底價23.48元競拍，2027/1/8掛牌", "前三季EPS 2.23元"]
        }
    },
    {
        "stock_id": "UNLISTED_瑞宇", "stock_name": "瑞宇", "main_industry": "半導體與設備檢測",
        "sub_industries": ["EDA驗證", "新股掛牌"],
        "theme_tags": ["創新板掛牌", "打入新思科技供應鏈"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-包打聽快報", "category_mentioned": "新股掛牌"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "打入新思科技供應鏈！Q3毛利率衝59.4%，明年獲利拚重返去年水準",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "擬登創新板之瑞宇揭露EDA大客戶為新思科技並跨入新專案，估EDA需求年增15-20%。前三季毛利率53.7%(Q3升至59.4%)，營收3.41億(-20.2%)受國防預算審議延宕影響，明年隨訂單回補拚獲利回升。",
            "key_points": ["大客戶為新思科技，Q3毛利率59.4%"]
        }
    },
    {
        "stock_id": "UNLISTED_華上生醫", "stock_name": "華上生醫", "main_industry": "生技醫療與保健",
        "sub_industries": ["生技新藥", "新股掛牌"],
        "theme_tags": ["明年1月下旬轉上櫃暫定30元", "剋必達銷售年增11倍"],
        "classification_entry": {"date": "2026-12-22", "source": "萬寶晚報-包打聽快報", "category_mentioned": "新股掛牌"},
        "analysis_entry": {
            "date": "2026-12-22", "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
            "title": "明年1月下旬以30元暫定價轉上櫃！前11月剋必達銷售增11倍",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "華上生醫預計明年1月下旬暫定30元轉上櫃(12/23業績發表會)。抗癌新藥剋必達乳癌已納健保、周邊T細胞淋巴癌完成審查可望年底明年初核准，三適應症銷售高峰估3-4億。前11月銷售1,420萬(+11倍)，法人估明年營收增2-3倍。",
            "key_points": ["暫定30元轉上櫃，前11月剋必達銷售增11倍"]
        }
    },
]

# 組合 batch_32_1222.json
batch_data = {
    "batch_id": "batch_32_1222",
    "created_at": datetime.now().astimezone().isoformat(timespec="seconds"),
    "processed_files": {
        "reports/12月份/萬寶產業報告-1222(萬寶晚報贈品).pdf": {
            "report_date": "2026-12-22",
            "report_type": "萬寶產業報告",
            "main_topic": "3C消費通路產業報告：逆勢上漲2.0%，廣宇營收年增76.6%",
            "extracted_stocks_count": len(stocks_ind_1222)
        },
        "reports/12月份/萬寶晚報-12_22.pdf": {
            "report_date": "2026-12-22",
            "report_type": "萬寶晚報",
            "main_topic": "昨漲官股大賣、今跌靠小股撐盤(重挫853點失守39,000)！美參眾院全票通過最嚴AI晶片出口管制，力旺破四千超越聯發科",
            "extracted_stocks_count": len(stocks_1222_evening)
        }
    },
    "industries_updates": [
        {
            "main_industry": "3C消費通路",
            "wanbao_70_sector": "3C消費通路 (7檔, 12/22逆勢+2.0%/近5日+9.9%排第23, 外資近5日買超2,741張, 11月營收158.8億/+7.9%)",
            "sub_categories": {
                "3C消費通路": {
                    "description": "7檔(12/22報告)：大盤跌2.2%之際逆勢漲2.0%，近5日漲9.9%排第23、11月營收158.8億(+7.9%，累計-10.9%)。外資近5日買超2,741張(由賣轉買，融資增減0張)。製造端廣宇/藍天撐盤，3C零售燦坤/全國電/順發仍疲弱",
                    "stocks": [
                        {"id": "2328", "name": "廣宇", "role": "AI伺服器出貨，11月+76.6%/近5日+16.7%最強"},
                        {"id": "2362", "name": "藍天", "role": "11月+30.5%/累計+14.9%最高，PBR 0.47倍"},
                        {"id": "2392", "name": "正崴", "role": "外資5日買159張，估P/E 2.8倍最低"},
                        {"id": "2373", "name": "震旦行", "role": "殖利率6.92%表列最高"},
                        {"id": "2430", "name": "燦坤", "role": "收15.6元近52週低點，11月-8.9%"},
                        {"id": "6154", "name": "順發", "role": "11月-2.7%，今年股價+3.4%"},
                        {"id": "6281", "name": "全國電", "role": "11月月增1.4%/年減2.8%"}
                    ],
                    "mentioned_unlisted_or_peers": []
                }
            },
            "report_entry": {
                "date": "2026-12-22",
                "source_file": "reports/12月份/萬寶產業報告-1222(萬寶晚報贈品).pdf",
                "headline": "3C消費通路逆勢上漲2.0%(近5日+9.9%)！廣宇AI伺服器帶動11月營收+76.6%",
                "summary": "大盤重挫2.2%之際，3C消費通路(7檔)逆勢漲2.0%，外資近5日轉買2,741張(融資增減0張)。基本面呈明顯分歧：製造端廣宇(11月+76.6%, 估P/E 154.8倍)與藍天(+30.5%, 累計+14.9%)撐盤，零售端燦坤/全國電/順發年減2.7%-8.9%。"
            }
        },
        {
            "main_industry": "綜合資訊軟體服務",
            "wanbao_70_sector": "綜合資訊軟體服務 (47檔, 12/22 +1.09%, 273億) / 軟體業 (64檔, +0.18%, 335億)",
            "report_entry": {
                "date": "2026-12-22",
                "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
                "headline": "資金避風港！PQC資安股逆勢抗跌：全景軟體12月飆144%、創泓科技11月純益+134%",
                "summary": "權值股重挫下，綜合資訊軟體服務(+1.09%)逆勢走紅。精選20檔PQC中小股中全景軟體(12月+144%)/中華資安(+99%)/創泓科技(+87%，11月自結EPS 1.25元/+134%)續強；中保科攜中華資安合資保華資安3年增10倍，奧義賽博AI代理人資安12月出貨。"
            }
        },
        {
            "main_industry": "生技醫療與保健",
            "wanbao_70_sector": "生技化工 (218檔, 12/22 +0.9%, 94.62億)",
            "report_entry": {
                "date": "2026-12-22",
                "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
                "headline": "浩鼎漲停(+102%/月)領軍中裕大量換手漲停，藥華藥獲奈米抗體授權法人買15.26億",
                "summary": "生技化工(+0.9%)成12/22撐盤指標：浩鼎漲停帶動中裕漲停(法人買2,374張)，藥華藥奪百奧賽圖全球授權(+15.26億法人買超)，美時奪肺癌靶向藥泰越菲權、台康生技EG12014美藥證申覆，華上生醫暫定30元明年1月轉上櫃。"
            }
        },
        {
            "main_industry": "PCB/MB產業",
            "wanbao_70_sector": "PCB/MB產業 (85檔, 12/22 -3.8%, 1,401億，重災區)",
            "report_entry": {
                "date": "2026-12-22",
                "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
                "headline": "主動ETF與法人雙重調節重災區！欣興跌停(-50.54億)、景碩再砸146.5億擴ABF仍重挫8.7%",
                "summary": "PCB/MB產業(-3.8%)為12/22重災區，玻纖布/CCL/載板同步回檔，欣興跌停(三大法人賣50.54億)、景碩跌8.7%(仍公告再增146.5億擴產ABF至2030年)；僅低基期楠梓電逆勢漲停(00982A大買3,218張)。牧德法說明年半導體/載板營收拚增8倍。"
            }
        },
        {
            "main_industry": "半導體與設備檢測",
            "wanbao_70_sector": "半導體產業 (254檔, 12/22 -2.37%, 3,843億) / 設備儀器 (85檔, -3.52%, 314億)",
            "report_entry": {
                "date": "2026-12-22",
                "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
                "headline": "美全票通過最嚴晶片管制衝擊台積電(賣117億)！力旺逆勢破四千超越聯發科、安世轉單續熱",
                "summary": "美國參眾院全票通過《2026年出口管制現代化法案》，台積電遭法人大賣117.37億、旺矽跌170元。亮點集中力旺收4,025元超越聯發科(法人買22.36億)、群聯(累計+301%)、功率半導體安世轉單(台半/強茂/德微)，以及大量(半導體B/B>3)/中砂(鑽石碟擴至11萬顆)/IET-KY(晶片法補助核准)。"
            }
        },
        {
            "main_industry": "網通/電信與光通訊",
            "wanbao_70_sector": "網通/電信產業 (221檔, 12/22 -2.42%, 4,697億)",
            "report_entry": {
                "date": "2026-12-22",
                "source_file": "reports/12月份/萬寶晚報-12_22.pdf",
                "headline": "PQC網通5檔續鎖漲停(達發/中磊/智易/神準/合勤控)，智邦遭美實體清單誤列跌停",
                "summary": "PQC題材續發威：合勤控(法人買12,085張居上市第1)、達發(漲停925元/買15.33億)、中磊/智易/神準齊鎖漲停，啟碁續揚。智邦誤列美實體清單跌停1,660元(大摩稱影響可控維持2,250元目標價)；聯亞11月自結EPS 2.31元(+320%)。TrendForce指AI網路102.4T世代轉向Chiplet恐爭搶先進封裝產能。"
            }
        }
    ],
    "chips_updates": chips_list,
    "stocks_updates": stocks_ind_1222 + stocks_1222_evening
}

output_path = os.path.join(BATCHES_DIR, "batch_32_1222.json")
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(batch_data, f, ensure_ascii=False, indent=2)

print(f"✅ 成功生成批次檔: {output_path} (個股解析: {len(batch_data['stocks_updates'])} 筆, 籌碼: {len(chips_list)} 筆)")

# 同步更新 macro_trends.json，加入 2026-12-22 國際與產業趨勢
trends_path = os.path.join(JSON_DIR, "macro_trends.json")
if os.path.exists(trends_path):
    with open(trends_path, "r", encoding="utf-8") as f:
        trends_data = json.load(f)
else:
    trends_data = {"updated_at": "", "schema_version": "1.0", "trends": []}

new_trends = [
    {
        "id": "trend_20261222_01",
        "date": "2026-12-22",
        "category": "地緣政治與監管政策",
        "title": "美眾議院331:0、參院一致通過最嚴《2026年出口管制現代化法案》！重挫台股853點失守39,000，市場關注12/23國安基金擴編1兆方向",
        "countries": ["台灣", "美國", "中國", "荷蘭"],
        "source_org": "萬寶晚報頭版 / 華山論劍 / 今晚HOT NEWS",
        "impact_horizon": "2026 Q4 - 2027",
        "sentiment": "偏空震盪（美出口管制升級、外資反手轉賣158億與八大行庫逢高調節123億，惟中小型股逆勢撐盤）",
        "topic_thread": "美國最嚴AI晶片出口管制法案、外資空單10.7萬口與12/23國安基金擴編1兆",
        "affected_industries": [
            "半導體與設備檢測",
            "網通/電信與光通訊",
            "PCB/MB產業"
        ],
        "related_stocks": [
            {"id": "2330", "name": "台積電", "type": "台股"},
            {"id": "2345", "name": "智邦", "type": "台股"},
            {"id": "", "name": "NVIDIA (NVDA)", "type": "國際企業"},
            {"id": "", "name": "ASML", "type": "國際企業"}
        ],
        "summary": "美眾議院以331:0、參議院一致同意通過《2026年出口管制現代化法案》並送交川普簽署，要求追蹤先進AI晶片流向、限制含艾司摩爾DUV浸潤式設備輸中，中國稱將堅決反制。台股12/22開低走低量縮跌853.2點(-2.2%)收38,667.49點失守39,000及月線(量7,071.86億)，外資轉賣158億(台指期空單-107,488口)、投信賣33億；八大行庫亦趁昨日大漲反手賣超123億(大賣台積電38.2億)。智邦因遭誤列美實體清單跌停。短線看38,500支撐、4萬壓力，焦點轉向12/23立法院財委會討論國安基金上調至1兆元。",
        "source_pdf": "reports/12月份/萬寶晚報-12_22.pdf",
        "source_page": "p.1-3"
    },
    {
        "id": "trend_20261222_02",
        "date": "2026-12-22",
        "category": "全球總體經濟",
        "title": "台灣11月外銷訂單1,309.8億美元創單月新高(+79.4%、連22紅)！立院三讀債券ETF停徵證交稅延長10年至2036年底",
        "countries": ["台灣", "美國"],
        "source_org": "萬寶晚報 今晚HOT NEWS / 包打聽快報",
        "impact_horizon": "2026 Q4 - 2036",
        "sentiment": "基本面與制度面偏多（AI訂單創高連22紅，且主動/被動債券ETF均享10年停徵證交稅利多）",
        "topic_thread": "AI驅動外銷訂單新高與債券ETF免徵證交稅十年延續",
        "affected_industries": [
            "半導體與設備檢測",
            "AI伺服器硬體、機構件與周邊",
            "金融保險產業"
        ],
        "related_stocks": [
            {"id": "2330", "name": "台積電", "type": "台股"},
            {"id": "", "name": "OpenAI", "type": "國際企業"}
        ],
        "summary": "經濟部公布11月外銷訂單1,309.8億美元創單月新高(年增79.4%、連22紅)，前11月累計1兆740億美元(+60.9%)；資訊通信(+85.1%)與電子產品(+104.9%)強勢。惟國際AI融資現雜音：部分金融機構要求OpenAI貸款期限由5年縮短至3年、募資目標由300億下修至200億美元。制度面，立法院三讀通過被動式債券ETF停徵證交稅延長10年至2036年底(主動式債券ETF自2027年亦納入，槓反除外)，目前規模約3兆元。",
        "source_pdf": "reports/12月份/萬寶晚報-12_22.pdf",
        "source_page": "p.3-4, p.10"
    },
    {
        "id": "trend_20261222_03",
        "date": "2026-12-22",
        "category": "科技與產業創新",
        "title": "大跌日資金鎖定PQC/機器人/生技三主軸！力旺破4,000超越聯發科、新代千金唯一漲停；網通ASIC轉Chiplet與安世轉單續燒",
        "countries": ["台灣", "美國", "歐洲"],
        "source_org": "萬寶晚報 華山論劍 / 精選圖表 / 今晚產業新聞 / 今晚爆個股",
        "impact_horizon": "2026 Q4 - 2028",
        "sentiment": "結構分化鮮明（避開受出口管制與年底結帳壓抑的AI硬體/載板，資金積極湧入PQC、機器人、生技與非紅轉單）",
        "topic_thread": "資金輪動三大中小主軸(PQC/機器人/生技)、102.4T網通Chiplet與功率半導體轉單",
        "affected_industries": [
            "綜合資訊軟體服務",
            "網通/電信與光通訊",
            "半導體與設備檢測",
            "生技醫療與保健",
            "AI伺服器硬體、機構件與周邊"
        ],
        "related_stocks": [
            {"id": "3529", "name": "力旺", "type": "台股"},
            {"id": "6526", "name": "達發", "type": "台股"},
            {"id": "7714", "name": "創泓科技", "type": "台股"},
            {"id": "7750", "name": "新代", "type": "台股"},
            {"id": "2049", "name": "上銀", "type": "台股"},
            {"id": "4174", "name": "浩鼎", "type": "台股"},
            {"id": "6446", "name": "藥華藥", "type": "台股"},
            {"id": "5425", "name": "台半", "type": "台股"},
            {"id": "2481", "name": "強茂", "type": "台股"}
        ],
        "summary": "12/22櫃買相對抗跌(29家漲停)，萬寶盤點20檔資金青睞中小股三大主軸：(1)PQC題材(力旺收4,025元超越聯發科、達發/中磊/智易/神準/合勤控漲停、全景軟體12月飆144%、創泓科技11月EPS 1.25元/+134%)；(2)機器人(新代千金唯一漲停1,790元、上銀大漲28.5元)；(3)生技(浩鼎/中裕漲停、藥華藥奪百奧賽圖授權)。產業端，安世半導體轉單推升台半(B/B 1.3)/強茂/德微，TrendForce指102.4T網通交換器ASIC轉向Chiplet將競逐先進封裝產能。",
        "source_pdf": "reports/12月份/萬寶晚報-12_22.pdf",
        "source_page": "p.2-5"
    },
    {
        "id": "trend_20261222_04",
        "date": "2026-12-22",
        "category": "資金與籌碼結構",
        "title": "主動ETF年底大洗牌！00981A重砍聯電16,368張、00982A掃楠梓電3,218張；法人爆賣台積電(-117億)/欣興(-51億)轉買網通與記憶體",
        "countries": ["台灣"],
        "source_org": "萬寶晚報 ETF Watch / 三大法人排行榜",
        "impact_horizon": "2026 Q4 - 2027 Q1",
        "sentiment": "年底機構換股劇烈（AI核心股與載板遭大量調節，資金轉進遠東新/楠梓電/中信金/合勤控/力旺/威剛）",
        "topic_thread": "主動ETF年底換股潮(砍聯電/載板、搶楠梓電/遠東新/網通)與3C消費通路外資轉買",
        "affected_industries": [
            "半導體與設備檢測",
            "PCB/MB產業",
            "網通/電信與光通訊",
            "金融保險產業",
            "3C消費通路"
        ],
        "related_stocks": [
            {"id": "2303", "name": "聯電", "type": "台股"},
            {"id": "2316", "name": "楠梓電", "type": "台股"},
            {"id": "3037", "name": "欣興", "type": "台股"},
            {"id": "1402", "name": "遠東新", "type": "台股"},
            {"id": "3704", "name": "合勤控", "type": "台股"},
            {"id": "2891", "name": "中信金", "type": "台股"},
            {"id": "2328", "name": "廣宇", "type": "台股"}
        ],
        "summary": "12/22主動ETF(23/27檔)換股動作猛烈：00981A一口氣重砍聯電16,368張(減逾1/4，近10日5檔主動ETF淨減20,015張無一加碼)；00982A大買逆勢漲停的楠梓電3,218張(累計6,870張)；00406A於12/16-21連買欣興，12/22雖整體主動ETF淨減欣興571張但該基金仍持3,978張；外資則連3日賣超00406A達21.73萬張(近40日賣140.93萬張)。三大法人現貨狂賣台積電(-117.37億)/欣興(-50.54億)/中信金(-23.14億)，逆勢買超瑞昱(+16.34億)/達發(+15.33億)/藥華藥(+15.26億)/力旺(+22.36億)/群聯(+11.65億)。另3C消費通路逆勢+2.0%，外資近5日轉買2,741張(集中廣宇)。",
        "source_pdf": "reports/12月份/萬寶晚報-12_22.pdf",
        "source_page": "p.11-13 / 1222產業報告"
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
