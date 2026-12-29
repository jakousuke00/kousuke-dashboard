# -*- coding: utf-8 -*-
import os
import json
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
JSON_DIR = os.path.join(BASE_DIR, "json_data")
BATCHES_DIR = os.path.join(JSON_DIR, "batches")
os.makedirs(BATCHES_DIR, exist_ok=True)

# 2026-12-29 IPC工業電腦產業報告 & 萬寶晚報 籌碼資料
chips_list = [
    # ================= 2026-12-29 IPC工業電腦產業報告 (13檔表列) =================
    {"stock_id": "6416", "stock_name": "瑞祺電通", "date": "2026-12-29", "category": "IPC工業電腦報告外資買超 / 創52週新高", "detail": "12/29大漲14元收208.50元創52週新高(近5日+22.65%表列第1、近20日+96.7%)；近5日外資買超2,576張"},
    {"stock_id": "8050", "stock_name": "廣積", "date": "2026-12-29", "category": "IPC工業電腦報告外資買超第1 / 三大法人合計買超(上櫃張數第1/金額第4)", "detail": "12/29漲7.1%收78.50元(近5日+12.79%)；近5日外資買超6,103張居表列第1(近20日法人+1.5萬張/外資+14,147張)；本日三大法人買超4,005張(+3.14億元)居上櫃張數第1"},
    {"stock_id": "7710", "stock_name": "東擎科技", "date": "2026-12-29", "category": "IPC工業電腦報告外資微賣", "detail": "12/29收143.50元，近5日漲7.89%；近5日外資賣超74張"},
    {"stock_id": "2397", "stock_name": "友通", "date": "2026-12-29", "category": "IPC工業電腦報告外資買超 / 創52週新高", "detail": "12/29漲1元收71.40元創52週新高(近5日+7.69%)；近5日外資買超909張"},
    {"stock_id": "6245", "stock_name": "立端", "date": "2026-12-29", "category": "IPC工業電腦報告外資賣超", "detail": "12/29漲4.09%收165.50元(近5日+7.47%)；近5日外資賣超2,728張"},
    {"stock_id": "3022", "stock_name": "威強電", "date": "2026-12-29", "category": "IPC工業電腦報告外資買超", "detail": "12/29漲8.7%收102.50元(近5日+6.88%)；近5日外資買超3,143張"},
    {"stock_id": "3005", "stock_name": "神基", "date": "2026-12-29", "category": "IPC工業電腦報告投信大買 / 外資賣超", "detail": "12/29收127.00元(近5日+4.96%)；近5日投信買超1.2萬張、外資賣超3,022張"},
    {"stock_id": "6414", "stock_name": "樺漢", "date": "2026-12-29", "category": "IPC工業電腦報告外資買超", "detail": "12/29收375.50元(近5日+2.88%)；近5日外資買超220張"},
    {"stock_id": "6166", "stock_name": "凌華", "date": "2026-12-29", "category": "IPC工業電腦報告外資買超", "detail": "12/29收140.50元(近5日+0.72%)；近5日外資買超1,215張"},
    {"stock_id": "8234", "stock_name": "新漢", "date": "2026-12-29", "category": "IPC工業電腦報告外資買超 / 三大法人合計買超(上櫃張數第3)", "detail": "12/29收83.10元(近5日+0.36%)；近5日外資買超2,262張；本日上櫃三大法人買超2,165張(+1.8億元)"},
    {"stock_id": "2395", "stock_name": "研華", "date": "2026-12-29", "category": "IPC工業電腦報告投信買超 / 外資賣超", "detail": "12/29漲4.0%收838.00元(今年+197.2%、近20日成交731.6億居首)；近5日投信買超2,922張、外資賣超1,296張"},
    {"stock_id": "5490", "stock_name": "同亨", "date": "2026-12-29", "category": "IPC工業電腦報告外資買超 / 外資連3買(近20日上櫃第5)", "detail": "12/29收51.90元(近5日-2.08%)；近5日外資買超3,246張連3買(近20日+4,993張)"},
    {"stock_id": "4916", "stock_name": "事欣科", "date": "2026-12-29", "category": "IPC工業電腦報告外資/法人賣超", "detail": "12/29收94.90元(近5日-14.50%表列最弱)；近5日外資賣超3,693張、法人合計賣超4,093張居表列最多"},

    # ================= 2026-12-29 三大法人合計買賣超 TOP 10 (上市張數/金額) =================
    {"stock_id": "2303", "stock_name": "聯電", "date": "2026-12-29", "category": "三大法人合計買超(上市張數第1/金額第6) / 主動型ETF減碼第9", "detail": "買超20,417張(+17.31億元)居上市張數第1；主動ETF減碼-163張(持有77,981張)"},
    {"stock_id": "2353", "stock_name": "宏碁", "date": "2026-12-29", "category": "三大法人合計買超(上市張數第2) / 主動型ETF新增第1", "detail": "三大法人買超16,683張(+5.19億元)；主動ETF新增+9,877張(1檔持有，比重1.24%)居首"},
    {"stock_id": "3481", "stock_name": "群創", "date": "2026-12-29", "category": "三大法人合計買超(上市張數第3)", "detail": "買超15,398張，金額+4.78億元"},
    {"stock_id": "2317", "stock_name": "鴻海", "date": "2026-12-29", "category": "三大法人合計買超(上市張數第4/金額第2) / 主動型ETF加碼第4", "detail": "買超14,036張(+32.14億元)；3檔主動ETF加碼+1,851張(持有21,256張，比重13.81%)"},
    {"stock_id": "6770", "stock_name": "力積電", "date": "2026-12-29", "category": "三大法人合計買超(上市張數第5)", "detail": "買超12,765張，金額+6.11億元"},
    {"stock_id": "2409", "stock_name": "友達", "date": "2026-12-29", "category": "三大法人合計買超(上市張數第6)", "detail": "買超11,465張，金額+2.45億元"},
    {"stock_id": "2344", "stock_name": "華邦電", "date": "2026-12-29", "category": "三大法人合計買超(上市張數第7)", "detail": "大漲逾5%，三大法人買超11,057張(+11.22億元)"},
    {"stock_id": "2313", "stock_name": "華通", "date": "2026-12-29", "category": "三大法人合計買超(上市張數第8/金額第7) / 主動型ETF加碼第2", "detail": "大漲8.26%，三大法人買超8,359張(+15.88億元)；主動ETF加碼+2,400張(00992A新建1,900張、00403A+500張；近10日5檔共加碼10,555張，持有17,949張)"},
    {"stock_id": "2408", "stock_name": "南亞科", "date": "2026-12-29", "category": "三大法人合計買超(上市張數第9/金額第3)", "detail": "大漲逾5%，三大法人買超7,545張(+21.69億元)"},
    {"stock_id": "4540", "stock_name": "全球傳動", "date": "2026-12-29", "category": "三大法人合計買超(上市張數第10) / 外資近20日上市第3", "detail": "漲3.2元收75.1元(12月+56%)；三大法人買超6,157張(+4.62億元)；外資12月買超4,712張(近20日+10,890張)"},
    {"stock_id": "2454", "stock_name": "聯發科", "date": "2026-12-29", "category": "三大法人合計買超(上市金額第1) / 主動型ETF加碼第17", "detail": "三大法人買超1,845張(+67.79億元)居上市金額第1；主動ETF加碼+156張(持有15,071張，比重133.60%，22檔持有)"},
    {"stock_id": "2330", "stock_name": "台積電", "date": "2026-12-29", "category": "三大法人合計買超(上市金額第4)", "detail": "漲0.94%收2,140元，三大法人買超992張(+21.23億元)"},
    {"stock_id": "3037", "stock_name": "欣興", "date": "2026-12-29", "category": "三大法人合計買超(上市金額第5)", "detail": "漲停(+9.95%)，三大法人買超3,221張(+19.59億元)；近10日主動ETF加碼4,930張(主要集中00406A買5,078張)"},
    {"stock_id": "2327", "stock_name": "國巨*", "date": "2026-12-29", "category": "三大法人合計買超(上市金額第8)", "detail": "買超4,144張，金額+14.13億元"},
    {"stock_id": "2308", "stock_name": "台達電", "date": "2026-12-29", "category": "三大法人合計買超(上市金額第9) / 主動型ETF加碼第12", "detail": "大漲5.26%，三大法人買超1,201張(+13.21億元)；2檔主動ETF加碼+350張(持有15,022張，比重37.75%)"},
    {"stock_id": "2301", "stock_name": "光寶科", "date": "2026-12-29", "category": "三大法人合計買超(上市金額第10) / 主動型ETF加碼第19", "detail": "大漲6.73%，三大法人買超5,459張(+12.56億元)；2檔主動ETF加碼+116張(持有4,173張)"},

    {"stock_id": "2886", "stock_name": "兆豐金", "date": "2026-12-29", "category": "三大法人合計賣超(上市張數第1/金額第5)", "detail": "賣超12,523張(-5.33億元)居上市張數第1"},
    {"stock_id": "2880", "stock_name": "華南金", "date": "2026-12-29", "category": "三大法人合計賣超(上市張數第2/金額第7) / 外資連10買", "detail": "本日賣超10,357張(-3.75億元)；惟外資連10買近5日+413,057張(近20日+686,074張)"},
    {"stock_id": "2610", "stock_name": "華航", "date": "2026-12-29", "category": "三大法人合計賣超(上市張數第3)", "detail": "賣超8,741張，金額-1.8億元"},
    {"stock_id": "2890", "stock_name": "永豐金", "date": "2026-12-29", "category": "三大法人合計賣超(上市張數第4/金額第9)", "detail": "賣超8,606張，金額-2.78億元"},
    {"stock_id": "2891", "stock_name": "中信金", "date": "2026-12-29", "category": "三大法人合計賣超(上市張數第5/金額第6) / 主動型ETF加碼第5", "detail": "三大法人賣超7,070張(-4.06億元)；2檔主動ETF逆勢加碼+1,700張(持有27,066張)"},
    {"stock_id": "8422", "stock_name": "可寧衛*", "date": "2026-12-29", "category": "三大法人合計賣超(上市張數第6)", "detail": "賣超6,709張，金額-1.53億元"},
    {"stock_id": "2801", "stock_name": "彰銀", "date": "2026-12-29", "category": "三大法人合計賣超(上市張數第7)", "detail": "賣超6,002張，金額-1.37億元"},
    {"stock_id": "2845", "stock_name": "遠東銀", "date": "2026-12-29", "category": "三大法人合計賣超(上市張數第8)", "detail": "賣超5,983張，金額-0.68億元"},
    {"stock_id": "1402", "stock_name": "遠東新", "date": "2026-12-29", "category": "三大法人合計賣超(上市張數第9)", "detail": "賣超5,136張，金額-1.34億元"},
    {"stock_id": "1102", "stock_name": "亞泥", "date": "2026-12-29", "category": "三大法人合計賣超(上市張數第10)", "detail": "賣超5,103張，金額-1.62億元"},
    {"stock_id": "6213", "stock_name": "聯茂", "date": "2026-12-29", "category": "三大法人合計賣超(上市金額第1)", "detail": "賣超3,573張(-15.19億元)居上市金額第1"},
    {"stock_id": "3189", "stock_name": "景碩", "date": "2026-12-29", "category": "三大法人合計賣超(上市金額第2) / 主動型ETF加碼第9", "detail": "漲停(+9.97%)，三大法人賣超3,858張(-15.1億元)；主動ETF加碼+805張(持有9,481張，惟近10日仍減9,091張)"},
    {"stock_id": "3661", "stock_name": "世芯-KY", "date": "2026-12-29", "category": "三大法人合計賣超(上市金額第3) / 主動型ETF減碼第17", "detail": "漲45元，三大法人賣超328張(-12.64億元)；主動ETF 3檔微減-2張(持有1,706張)"},
    {"stock_id": "4958", "stock_name": "臻鼎-KY", "date": "2026-12-29", "category": "三大法人合計賣超(上市金額第4)", "detail": "賣超3,770張，金額-10.2億元"},
    {"stock_id": "2383", "stock_name": "台光電", "date": "2026-12-29", "category": "三大法人合計賣超(上市金額第8) / 主動型ETF加碼第18", "detail": "收漲280元，三大法人微賣90張(-3.1億元)；2檔主動ETF加碼+120張(持有14,263張，比重111.02%)"},
    {"stock_id": "3702", "stock_name": "大聯大", "date": "2026-12-29", "category": "三大法人合計賣超(上市金額第10) / 主動型ETF減碼第1 / 投信連14買", "detail": "本日跌3.78%，三大法人賣超2,884張(-2.65億元)；主動ETF減碼-1,620張(持有25,992張)；惟近20日投信仍連14買+150,175張"},

    # ================= 2026-12-29 三大法人合計買賣超 TOP 10 (上櫃張數/金額) =================
    {"stock_id": "5347", "stock_name": "世界先進", "date": "2026-12-29", "category": "三大法人合計買超(上櫃張數第2/金額第7)", "detail": "買超2,246張，金額+2.71億元"},
    {"stock_id": "1815", "stock_name": "富喬", "date": "2026-12-29", "category": "三大法人合計買超(上櫃張數第4) / 主動型ETF加碼第3", "detail": "買超1,831張(+1.62億元)；主動ETF加碼+2,200張(持有29,021張)"},
    {"stock_id": "3264", "stock_name": "欣銓", "date": "2026-12-29", "category": "三大法人合計買超(上櫃張數第5/金額第6)", "detail": "買超1,819張，金額+2.71億元"},
    {"stock_id": "6147", "stock_name": "頎邦", "date": "2026-12-29", "category": "三大法人合計買超(上櫃張數第6)", "detail": "買超1,688張，金額+2.24億元"},
    {"stock_id": "8299", "stock_name": "群聯", "date": "2026-12-29", "category": "三大法人合計買超(上櫃張數第7/金額第1) / 投信連2買", "detail": "大漲8%收1,785元，三大法人買超1,352張(+24.14億元)居上櫃金額第1；投信近20日+5,656張"},
    {"stock_id": "8069", "stock_name": "元太", "date": "2026-12-29", "category": "三大法人合計買超(上櫃張數第8)", "detail": "買超1,220張，金額+1.83億元"},
    {"stock_id": "4174", "stock_name": "浩鼎", "date": "2026-12-29", "category": "三大法人合計買超(上櫃張數第9) / 投信近20日上櫃第4", "detail": "跌4.5元收171.5元，三大法人逆勢買超1,082張(+1.85億元)；投信近20日+4,382張"},
    {"stock_id": "5309", "stock_name": "系統電", "date": "2026-12-29", "category": "三大法人合計買超(上櫃張數第10)", "detail": "漲4.56%，買超1,032張(+0.51億元)"},
    {"stock_id": "3105", "stock_name": "穩懋", "date": "2026-12-29", "category": "三大法人合計買超(上櫃金額第2) / 主動型ETF減碼第5", "detail": "漲停(+9.9%)收577元，三大法人買超912張(+5.26億元)；投信近20日+24,939張；主動ETF減碼-249張"},
    {"stock_id": "3529", "stock_name": "力旺", "date": "2026-12-29", "category": "三大法人合計買超(上櫃金額第3) / 投信連6買 / 主動型ETF連5加碼", "detail": "漲160元收3,985元，三大法人買超118張(+4.72億元)；主動ETF連5日加碼498張(00406A兩日200→527張)，本日2檔加碼+166張"},
    {"stock_id": "5274", "stock_name": "信驊", "date": "2026-12-29", "category": "三大法人合計買超(上櫃金額第5)", "detail": "買超28張，金額+2.79億元"},
    {"stock_id": "4979", "stock_name": "華星光", "date": "2026-12-29", "category": "三大法人合計買超(上櫃金額第8)", "detail": "漲停，買超916張(+2.7億元)"},
    {"stock_id": "3293", "stock_name": "鈊象", "date": "2026-12-29", "category": "三大法人合計買超(上櫃金額第9) / 外資連16買", "detail": "買超328張(+2.69億元)；外資連16買近5日+4,312張(近20日+13,821張)"},
    {"stock_id": "6811", "stock_name": "宏碁資訊", "date": "2026-12-29", "category": "三大法人合計買超(上櫃金額第10)", "detail": "買超813張，金額+2.39億元"},

    {"stock_id": "3260", "stock_name": "威剛", "date": "2026-12-29", "category": "三大法人合計賣超(上櫃張數第1/金額第1) / 投信近20日上櫃第1", "detail": "三大法人賣超1,947張(-6.09億元)居上櫃雙冠；惟近20日投信仍買超32,896張"},
    {"stock_id": "7777", "stock_name": "能率亞洲", "date": "2026-12-29", "category": "三大法人合計賣超(上櫃張數第2)", "detail": "賣超1,233張，金額-0.4億元"},
    {"stock_id": "6697", "stock_name": "東捷資訊", "date": "2026-12-29", "category": "三大法人合計賣超(上櫃張數第3)", "detail": "賣超975張，金額-0.7億元"},
    {"stock_id": "8932", "stock_name": "智通*", "date": "2026-12-29", "category": "三大法人合計賣超(上櫃張數第4)", "detail": "賣超733張，金額-0.21億元"},
    {"stock_id": "3211", "stock_name": "順達", "date": "2026-12-29", "category": "三大法人合計賣超(上櫃張數第5/金額第8)", "detail": "賣超728張，金額-1.18億元"},
    {"stock_id": "6188", "stock_name": "廣明", "date": "2026-12-29", "category": "三大法人合計賣超(上櫃張數第6)", "detail": "賣超671張，金額-0.36億元"},
    {"stock_id": "6274", "stock_name": "台燿", "date": "2026-12-29", "category": "三大法人合計賣超(上櫃張數第7/金額第3)", "detail": "賣超668張，金額-3.71億元"},
    {"stock_id": "5392", "stock_name": "能率", "date": "2026-12-29", "category": "三大法人合計賣超(上櫃張數第8)", "detail": "賣超591張，金額-0.2億元"},
    {"stock_id": "3441", "stock_name": "聯一光", "date": "2026-12-29", "category": "三大法人合計賣超(上櫃張數第9/金額第10)", "detail": "賣超586張，金額-0.8億元"},
    {"stock_id": "6690", "stock_name": "安碁資訊", "date": "2026-12-29", "category": "三大法人合計賣超(上櫃張數第10/金額第6)", "detail": "賣超539張，金額-2億元"},
    {"stock_id": "3081", "stock_name": "聯亞", "date": "2026-12-29", "category": "三大法人合計賣超(上櫃金額第2)", "detail": "賣超394張，金額-5.48億元"},
    {"stock_id": "4749", "stock_name": "新應材", "date": "2026-12-29", "category": "三大法人合計賣超(上櫃金額第4)", "detail": "賣超520張，金額-3.11億元"},
    {"stock_id": "3491", "stock_name": "昇達科", "date": "2026-12-29", "category": "三大法人合計賣超(上櫃金額第5)", "detail": "跌15元，賣超195張(-2.91億元)"},
    {"stock_id": "6510", "stock_name": "精測", "date": "2026-12-29", "category": "三大法人合計賣超(上櫃金額第7) / 外資連7買", "detail": "三大法人賣超95張(-1.65億元)；惟外資連7買近5日+1,551張(近20日+2,402張)"},
    {"stock_id": "3680", "stock_name": "家登", "date": "2026-12-29", "category": "三大法人合計賣超(上櫃金額第9)", "detail": "賣超237張，金額-0.99億元"},

    # ================= 2026-12-29 主動型ETF合併持股差異 & 外資/投信近20日焦點 =================
    {"stock_id": "8046", "stock_name": "南電", "date": "2026-12-29", "category": "主動型ETF加碼第6", "detail": "漲停，主動ETF加碼+1,024張(持有6,359張，惟近10日仍減1,722張)"},
    {"stock_id": "1303", "stock_name": "南亞", "date": "2026-12-29", "category": "主動型ETF加碼第7", "detail": "漲5.26%，主動ETF加碼+1,000張(持有66,729張，比重34.84%)"},
    {"stock_id": "3711", "stock_name": "日月光投控", "date": "2026-12-29", "category": "主動型ETF加碼第8", "detail": "加碼+950張(持有67,011張，比重63.34%，18檔持有)"},
    {"stock_id": "1519", "stock_name": "華城", "date": "2026-12-29", "category": "主動型ETF加碼第10", "detail": "2檔加碼+465張(持有3,512張)"},
    {"stock_id": "2345", "stock_name": "智邦", "date": "2026-12-29", "category": "主動型ETF加碼第11", "detail": "2檔加碼+390張(持有18,964張，比重54.59%)"},
    {"stock_id": "2464", "stock_name": "盟立", "date": "2026-12-29", "category": "主動型ETF新增第13 / 投信12月大買", "detail": "收201元(12月+35%)，主動ETF新增+330張(1檔持有)；12月投信買4,655張、外資賣1,086張"},
    {"stock_id": "6223", "stock_name": "旺矽", "date": "2026-12-29", "category": "主動型ETF加碼第14", "detail": "2檔加碼+270張(持有7,863張，比重51.33%)"},
    {"stock_id": "3017", "stock_name": "奇鋐", "date": "2026-12-29", "category": "主動型ETF加碼第15", "detail": "加碼+180張(持有20,931張，比重111.06%)"},
    {"stock_id": "2548", "stock_name": "華固", "date": "2026-12-29", "category": "主動型ETF加碼第20 / 投信近20日上市第1", "detail": "主動ETF加碼+106張(持有461張)；投信連9買近20日+31,763張(收110元)"},
    {"stock_id": "3596", "stock_name": "智易", "date": "2026-12-29", "category": "主動型ETF減碼第2", "detail": "減碼-360張(持有349張)"},
    {"stock_id": "6715", "stock_name": "嘉基", "date": "2026-12-29", "category": "主動型ETF減碼第3 / 外資連11買", "detail": "主動ETF減碼-360張(持有953張)；外資連11買近20日+4,132張"},
    {"stock_id": "3665", "stock_name": "貿聯-KY", "date": "2026-12-29", "category": "主動型ETF減碼第4 / 外資連7買", "detail": "主動ETF 3檔減碼-297張(持有8,773張)；外資連7買近20日+9,152張"},
    {"stock_id": "2027", "stock_name": "大成鋼", "date": "2026-12-29", "category": "主動型ETF減碼第6", "detail": "減碼-249張(持有1,813張)"},
    {"stock_id": "2049", "stock_name": "上銀", "date": "2026-12-29", "category": "主動型ETF減碼第7 / 投信12月大買", "detail": "收398元(12月+32%)；主動ETF減碼-220張(持有1,162張)；12月投信狂買9,713張、外資賣2,099張"},
    {"stock_id": "6285", "stock_name": "啟碁", "date": "2026-12-29", "category": "主動型ETF減碼第8 / 投信近20日上市第6", "detail": "主動ETF減碼-190張(持有8,139張)；投信近20日買33,297張"},
    {"stock_id": "6805", "stock_name": "富世達", "date": "2026-12-29", "category": "主動型ETF減碼第10", "detail": "漲停(+9.88%)，主動ETF 2檔減碼-159張(持有4,005張)"},
    {"stock_id": "3036", "stock_name": "文曄", "date": "2026-12-29", "category": "主動型ETF減碼第11 / 投信連13買", "detail": "主動ETF減碼-83張(持有10,374張)；投信連13買近20日+97,933張"},
    {"stock_id": "2451", "stock_name": "創見", "date": "2026-12-29", "category": "投信近20日買超上市第2(連14買)", "detail": "投信連14買，近5日+24,801張、近20日+39,130張(收301.5元)"},
    {"stock_id": "5388", "stock_name": "中磊", "date": "2026-12-29", "category": "外資近20日買超上市第1(連9買) / 創52週新高", "detail": "收113元創52週新高；外資連9買近5日+39,626張、近20日+50,981張"},
    {"stock_id": "2379", "stock_name": "瑞昱", "date": "2026-12-29", "category": "外資近20日買超上市第5(連12買) / 創52週新高", "detail": "漲20元收910元創52週新高；外資連12買近20日+28,891張"},
    {"stock_id": "6199", "stock_name": "天品", "date": "2026-12-29", "category": "外資近20日買超上櫃第1", "detail": "外資近20日+5,645張(收191元)"},
    {"stock_id": "4576", "stock_name": "大銀微系統", "date": "2026-12-29", "category": "靈巧手12月外資/投信同步大買", "detail": "收301.5元(12月+58%)；12月外資+6,086張、投信+617張"},
]

# 2026-12-29 IPC工業電腦產業報告 (13檔表列)
stocks_ind_1229 = [
    {
        "stock_id": "6416", "stock_name": "瑞祺電通", "main_industry": "網通/電信與光通訊",
        "sub_industries": ["IPC工業電腦", "IPC-資安"],
        "theme_tags": ["IPC工業電腦", "近5日漲22.65%第1", "近20日飆96.7%", "創52週新高"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶產業報告-IPC工業電腦", "category_mentioned": "IPC-資安"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶產業報告-1229(萬寶晚報贈品).pdf",
            "title": "創52週新高208.5元(近20日+96.7%)！獲美客戶長約、11月+61.8%",
            "close_price": 208.5, "est_eps": 7.4, "est_pe": 28.2,
            "content": "瑞祺電通(6416)12/29漲14元收208.50元創52週新高，近5日漲22.65%居表列第1、近20日暴漲96.7%。11月營收月減11.5%、年增61.8%(累計+39.7%)，11月底法說會指與既有美客戶再取得長約。近5日外資買超2,576張。估2026 EPS 7.4元(P/E 28.2倍)。",
            "key_points": ["創52週新高208.5元，近20日+96.7%", "估EPS 7.4元(P/E 28.2倍)"]
        }
    },
    {
        "stock_id": "8050", "stock_name": "廣積", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "IPC-邊緣AI"],
        "theme_tags": ["IPC工業電腦", "11月營收+235.3%第1", "外資5日買6,103張第1"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶產業報告-IPC工業電腦", "category_mentioned": "IPC-邊緣AI"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶產業報告-1229(萬寶晚報贈品).pdf",
            "title": "11月營收狂增235.3%居首！外資5日大買6,103張表列第1",
            "close_price": 78.5, "est_eps": 4.8, "est_pe": 16.4,
            "content": "廣積(8050)12/29大漲7.1%收78.50元(近5日+12.79%)；11月營收年增235.3%表列第1，近5日外資買超6,103張居首(近20日法人+1.5萬張)。萬寶估2026 EPS 4.8元(P/E 16.4倍)。",
            "key_points": ["11月營收+235.3%表列第1，外資5日買6,103張", "估EPS 4.8元(P/E 16.4倍)"]
        }
    },
    {
        "stock_id": "7710", "stock_name": "東擎科技", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "IPC-邊緣AI"],
        "theme_tags": ["IPC工業電腦", "累計營收+84.0%表列第1"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶產業報告-IPC工業電腦", "category_mentioned": "IPC-邊緣AI"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶產業報告-1229(萬寶晚報贈品).pdf",
            "title": "今年累計營收+84.0%表列第1！通過安全開發符合性檢驗",
            "close_price": 143.5, "est_eps": 10.0, "est_pe": 14.4,
            "content": "東擎科技(7710)12/29收143.50元(近5日+7.89%)；11月營收年增45.5%、今年累計年增84.0%表列第1，並通過安全產品開發流程符合性檢驗。估2026 EPS 10.0元(P/E 14.4倍)。",
            "key_points": ["累計+84.0%居首，估EPS 10.0元(P/E 14.4倍)"]
        }
    },
    {
        "stock_id": "2397", "stock_name": "友通", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦"],
        "theme_tags": ["IPC工業電腦", "創52週新高", "11月營收+55.5%"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶產業報告-IPC工業電腦", "category_mentioned": "IPC工業電腦"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶產業報告-1229(萬寶晚報贈品).pdf",
            "title": "創52週新高71.4元，11月營收+55.5%、外資5日買909張",
            "close_price": 71.4, "est_eps": 4.6, "est_pe": 15.5,
            "content": "友通(2397)12/29漲1元收71.40元創52週新高(近5日+7.69%)；11月營收年增55.5%，近5日外資買超909張。估EPS 4.6元(P/E 15.5倍)。",
            "key_points": ["創52週新高71.4元，估EPS 4.6元"]
        }
    },
    {
        "stock_id": "6245", "stock_name": "立端", "main_industry": "網通/電信與光通訊",
        "sub_industries": ["IPC工業電腦", "IPC-資安"],
        "theme_tags": ["網安占約7成", "11月EPS 0.68元", "BB值逾1.5"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶產業報告-IPC工業電腦", "category_mentioned": "IPC-資安"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶產業報告-1229(萬寶晚報贈品).pdf",
            "title": "11月營收年增67.4%、單月EPS 0.68元！網安占7成明年高雙位數成長",
            "close_price": 165.5, "est_eps": 5.4, "est_pe": 30.6,
            "content": "立端(6245)12/29漲4.09%收165.50元(近5日+7.47%)；網安應用占營收約7成，11月自結營收8.62億(+67%)、淨利1億(+156%)、單月EPS 0.68元。受惠AI代理與歐盟網路韌性法案，BB值逾1.5，明年營收拚高雙位數成長。估EPS 5.4元(P/E 30.6倍)。",
            "key_points": ["11月EPS 0.68元(+156%)，BB值逾1.5", "估EPS 5.4元(P/E 30.6倍)"]
        }
    },
    {
        "stock_id": "3022", "stock_name": "威強電", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "機器人"],
        "theme_tags": ["IPC工業電腦", "11月營收+98.6%(月增51.8%)", "歐盟網路韌性法案"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶產業報告-IPC工業電腦", "category_mentioned": "IPC工業電腦"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶產業報告-1229(萬寶晚報贈品).pdf",
            "title": "大漲8.7%收102.5元！11月營收+98.6%(月增51.8%)、外資買3,143張",
            "close_price": 102.5, "est_eps": 7.5, "est_pe": 13.7,
            "content": "威強電(3022)12/29漲8.7%收102.50元(近5日+6.88%)；11月營收月增51.8%、年增98.6%，因應歐盟網路韌性法案與德凱簽署MOU。近5日外資買超3,143張。估2026 EPS 7.5元(P/E 13.7倍)。",
            "key_points": ["11月營收+98.6%(月增51.8%)", "估EPS 7.5元(P/E 13.7倍)"]
        }
    },
    {
        "stock_id": "3005", "stock_name": "神基", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "強固型電腦"],
        "theme_tags": ["IPC工業電腦", "投信5日買1.2萬張"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶產業報告-IPC工業電腦", "category_mentioned": "IPC工業電腦"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶產業報告-1229(萬寶晚報贈品).pdf",
            "title": "投信5日狂買1.2萬張！11月營收年增15.0%",
            "close_price": 127.0, "est_eps": 8.8, "est_pe": 14.4,
            "content": "神基(3005)12/29收127.00元(近5日+4.96%)；11月營收年增15.0%，近5日投信買超1.2萬張、外資賣超3,022張。估EPS 8.8元(P/E 14.4倍)。",
            "key_points": ["投信近5日大買1.2萬張，估EPS 8.8元"]
        }
    },
    {
        "stock_id": "6414", "stock_name": "樺漢", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "IPC-POS機"],
        "theme_tags": ["IPC工業電腦", "估EPS 28.0元(P/E 13.4倍)"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶產業報告-IPC工業電腦", "category_mentioned": "IPC-POS機"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶產業報告-1229(萬寶晚報贈品).pdf",
            "title": "11月營收年增21.7%，估2026 EPS 28.0元(P/E 13.4倍)",
            "close_price": 375.5, "est_eps": 28.0, "est_pe": 13.4,
            "content": "樺漢(6414)12/29收375.50元(近5日+2.88%)；11月營收年增21.7%，外資近5日買超220張。萬寶估2026 EPS 28.0元(P/E 13.4倍)。",
            "key_points": ["11月營收+21.7%，估EPS 28.0元(P/E 13.4倍)"]
        }
    },
    {
        "stock_id": "6166", "stock_name": "凌華", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "IPC-邊緣AI"],
        "theme_tags": ["IPC工業電腦", "11月營收+50.7%"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶產業報告-IPC工業電腦", "category_mentioned": "IPC-邊緣AI"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶產業報告-1229(萬寶晚報贈品).pdf",
            "title": "11月營收年增50.7%，外資近5日買超1,215張",
            "close_price": 140.5, "est_eps": 6.0, "est_pe": 23.4,
            "content": "凌華(6166)12/29收140.50元(近5日+0.72%)；11月營收年增50.7%，近5日外資買超1,215張。估EPS 6.0元(P/E 23.4倍)。",
            "key_points": ["11月營收+50.7%，估EPS 6.0元"]
        }
    },
    {
        "stock_id": "8234", "stock_name": "新漢", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "機器人"],
        "theme_tags": ["IPC工業電腦", "11月營收+95.5%"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶產業報告-IPC工業電腦", "category_mentioned": "IPC工業電腦"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶產業報告-1229(萬寶晚報贈品).pdf",
            "title": "11月營收年增95.5%，外資近5日買超2,262張",
            "close_price": 83.1, "est_eps": 1.3, "est_pe": 63.9,
            "content": "新漢(8234)12/29收83.10元(近5日+0.36%)；11月營收年增95.5%，近5日外資買超2,262張。估EPS 1.3元(P/E 63.9倍)。",
            "key_points": ["11月營收+95.5%，外資5日買2,262張"]
        }
    },
    {
        "stock_id": "2395", "stock_name": "研華", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "IPC龍頭與利基型廠"],
        "theme_tags": ["IPC龍頭", "前11月突破千億", "今年大漲197.2%"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶產業報告-IPC工業電腦", "category_mentioned": "IPC龍頭與利基型廠"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶產業報告-1229(萬寶晚報贈品).pdf",
            "title": "11月營收創歷史新高(+97.5%)/前11月破千億！今年大漲197.2%",
            "close_price": 838.0, "est_eps": 24.0, "est_pe": 34.9,
            "content": "研華(2395)12/29漲4.0%收838.00元(今年+197.2%、近20日成交731.6億表列第1)；11月營收創單月歷史新高(+97.5%)，前11月累計突破千億元大關(+57.1%)，北美與台灣最強。近5日投信買2,922張、外資賣1,296張。估EPS 24.0元(P/E 34.9倍)。",
            "key_points": ["11月創高+97.5%、前11月破千億(+57.1%)", "今年+197.2%，估EPS 24.0元"]
        }
    },
    {
        "stock_id": "5490", "stock_name": "同亨", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "IPC-POS機"],
        "theme_tags": ["IPC工業電腦", "11月營收+57.0%", "外資連3買"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶產業報告-IPC工業電腦", "category_mentioned": "IPC-POS機"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶產業報告-1229(萬寶晚報贈品).pdf",
            "title": "11月營收年增57.0%，外資近5日買3,246張",
            "close_price": 51.9, "est_eps": 3.0, "est_pe": 17.3,
            "content": "同亨(5490)12/29收51.90元(近5日-2.08%)；11月營收年增57.0%，外資近5日買超3,246張連3買(近20日+4,993張)。估EPS 3.0元(P/E 17.3倍)。",
            "key_points": ["11月營收+57.0%，外資5日買3,246張"]
        }
    },
    {
        "stock_id": "4916", "stock_name": "事欣科", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["IPC工業電腦", "IPC-博弈"],
        "theme_tags": ["IPC工業電腦", "11月營收+69.4%"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶產業報告-IPC工業電腦", "category_mentioned": "IPC-博弈"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶產業報告-1229(萬寶晚報贈品).pdf",
            "title": "11月營收+69.4%(累計+68.8%)，惟近5日回檔14.50%",
            "close_price": 94.9, "est_eps": 7.5, "est_pe": 12.7,
            "content": "事欣科(4916)12/29收94.90元(近5日-14.50%表列最弱)；11月營收年增69.4%、累計+68.8%。近5日法人合計賣超4,093張居表列最多(外資-3,693張)。估EPS 7.5元(P/E 12.7倍)。",
            "key_points": ["11月+69.4%/累計+68.8%，惟法人5日賣4,093張"]
        }
    },
]

# 2026-12-29 萬寶晚報 重點個股解析
stocks_1229_evening = [
    # ================= 阿樂情報站：仲恩生醫 (p.3-4) =================
    {
        "stock_id": "7729", "stock_name": "仲恩生醫", "main_industry": "生技醫療與保健",
        "sub_industries": ["再生醫療", "異體幹細胞新藥"],
        "theme_tags": ["1/12掛牌上市", "12/30公開申購", "Stemchymal日本試量產"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-阿樂情報站", "category_mentioned": "新股掛牌"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "12/30公開申購(1/12上市)，2027取證、臨床、全球授權三箭齊發",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "仲恩生醫(7729)競拍6,337張(低標130元)，12/30-1/4公開申購，預計2027/1/12上市。核心異體脂肪間質幹細胞新藥Stemchymal已完成日韓授權並於日本展開試量產(攜手Kohjin Bio/Cyto-Facto/Terumo)，部分專利效期至2037年，2027年邁向商業化關鍵轉折年。",
            "key_points": ["12/30公開申購、2027/1/12掛牌上市", "Stemchymal已完成日韓授權並於日本試量產"]
        }
    },

    # ================= 精選圖表：11檔機器人靈巧手概念股 (p.5) =================
    {
        "stock_id": "4760", "stock_name": "勤凱", "main_industry": "被動元件產業",
        "sub_industries": ["靈巧手", "材料與晶片"],
        "theme_tags": ["機器人靈巧手", "2027估EPS 14.6元"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-精選圖表", "category_mentioned": "靈巧手"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "入選11檔機器人靈巧手概念股(材料與晶片)，2026/2027估EPS 13/14.6元",
            "close_price": 201.5, "est_eps": 13.0, "est_pe": 15.5,
            "content": "勤凱(4760)收201.5元(12月-9%)，列萬贏家「靈巧手」概念股(材料與晶片)；估2026 EPS 13元、2027 EPS 14.6元。",
            "key_points": ["2026估13元、2027估14.6元"]
        }
    },
    {
        "stock_id": "6907", "stock_name": "雅特力-KY", "main_industry": "半導體與設備檢測",
        "sub_industries": ["MCU", "靈巧手"],
        "theme_tags": ["12/29漲停", "12月飆54%", "靈巧手"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-精選圖表", "category_mentioned": "靈巧手"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "12/29漲停收156元(12月+54%)！2027估EPS 10.8元",
            "close_price": 156.0, "est_eps": 9.0, "est_pe": 17.3,
            "content": "雅特力-KY(6907)12/29漲停(+9.86%)收156元(12月+54%)，列靈巧手概念股(材料與晶片)；估2026 EPS 9元、2027 EPS 10.8元。",
            "key_points": ["12/29漲停收156元(12月+54%)"]
        }
    },
    {
        "stock_id": "1597", "stock_name": "直得", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["靈巧手", "核心零組件與模組"],
        "theme_tags": ["機器人靈巧手", "12月漲26%"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-精選圖表", "category_mentioned": "靈巧手"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "收134元(12月+26%)，2026/2027估EPS 2.5/3.3元",
            "close_price": 134.0, "est_eps": 2.5, "est_pe": 53.6,
            "content": "直得(1597)12/29收134元(12月+26%)，列靈巧手核心零組件與模組；估2026 EPS 2.5元、2027 EPS 3.3元。",
            "key_points": ["2026估2.5元、2027估3.3元"]
        }
    },
    {
        "stock_id": "2049", "stock_name": "上銀", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["靈巧手", "核心零組件與模組"],
        "theme_tags": ["機器人靈巧手", "12月投信狂買9,713張"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-精選圖表", "category_mentioned": "靈巧手"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "收398元(12月+32%)、投信12月買9,713張！2027估EPS 14元",
            "close_price": 398.0, "est_eps": 10.2, "est_pe": 39.0,
            "content": "上銀(2049)12/29收398元(12月+32%)，12月投信大買9,713張、外資賣2,099張；估2026 EPS 10.2元、2027 EPS 14元。",
            "key_points": ["12月投信狂買9,713張，2027估EPS 14元"]
        }
    },
    {
        "stock_id": "2464", "stock_name": "盟立", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["靈巧手", "系統整合"],
        "theme_tags": ["機器人靈巧手", "12月漲35%"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-精選圖表", "category_mentioned": "靈巧手"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "收201元(12月+35%)！跨核心零組件與系統整合雙類",
            "close_price": 201.0, "est_eps": 6.6, "est_pe": 30.5,
            "content": "盟立(2464)12/29收201元(12月+35%)，同時名列靈巧手核心零組件與系統整合；12月投信買4,655張。估2026 EPS 6.6元、2027 EPS 4.6元。",
            "key_points": ["12月漲35%，投信12月買4,655張"]
        }
    },
    {
        "stock_id": "4540", "stock_name": "全球傳動", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["靈巧手", "核心零組件與模組"],
        "theme_tags": ["機器人靈巧手", "12月飆56%"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-精選圖表", "category_mentioned": "靈巧手"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "漲3.2元收75.1元(12月+56%)，2027估EPS 2.7元",
            "close_price": 75.1, "est_eps": 1.8, "est_pe": 41.7,
            "content": "全球傳動(4540)12/29收75.1元(12月+56%)，12月外資買4,712張；估2026 EPS 1.8元、2027 EPS 2.7元。",
            "key_points": ["12月飆56%，12月外資買4,712張"]
        }
    },
    {
        "stock_id": "4555", "stock_name": "氣立", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["靈巧手", "核心零組件與模組"],
        "theme_tags": ["機器人靈巧手", "12月漲19%"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-精選圖表", "category_mentioned": "靈巧手"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "收39.35元(12月+19%)，2026/2027估EPS 1.0/1.6元",
            "close_price": 39.35, "est_eps": 1.0, "est_pe": 39.4,
            "content": "氣立(4555)12/29收39.35元(12月+19%)，列靈巧手核心零組件與模組；估2026 EPS 1.0元、2027 EPS 1.6元。",
            "key_points": ["2026估1元、2027估1.6元"]
        }
    },
    {
        "stock_id": "4576", "stock_name": "大銀微系統", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["靈巧手", "核心零組件與模組"],
        "theme_tags": ["機器人靈巧手", "12月飆58%第1"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-精選圖表", "category_mentioned": "靈巧手"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "收301.5元(12月+58%居首)！12月外資大買6,086張、2027估EPS 8.4元",
            "close_price": 301.5, "est_eps": 6.0, "est_pe": 50.3,
            "content": "大銀微系統(4576)12/29收301.5元(12月+58%居11檔靈巧手第1)，12月外資買6,086張、投信買617張。估2026 EPS 6元、2027 EPS 8.4元。",
            "key_points": ["12月飆58%居首，2027估EPS 8.4元"]
        }
    },
    {
        "stock_id": "4583", "stock_name": "台灣精銳", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["靈巧手", "核心零組件與模組"],
        "theme_tags": ["機器人靈巧手", "大漲23元"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-精選圖表", "category_mentioned": "靈巧手"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "大漲23元收369元，2026/2027估EPS 14/15.5元",
            "close_price": 369.0, "est_eps": 14.0, "est_pe": 26.4,
            "content": "台灣精銳(4583)12/29大漲23元收369元(12月-1%)；估2026 EPS 14元、2027 EPS 15.5元。",
            "key_points": ["12/29大漲23元，2027估15.5元"]
        }
    },
    {
        "stock_id": "7750", "stock_name": "新代", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["靈巧手", "核心零組件與模組"],
        "theme_tags": ["機器人靈巧手", "2027估EPS 100元"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-精選圖表", "category_mentioned": "靈巧手"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "收1,605元(12月+24%)，2026/2027估EPS 88/100元",
            "close_price": 1605.0, "est_eps": 88.0, "est_pe": 18.2,
            "content": "新代(7750)12/29收1,605元(12月+24%)，12月投信買911張、外資賣1,205張；估2026 EPS 88元、2027 EPS 100元。",
            "key_points": ["2026估88元、2027估100元"]
        }
    },

    # ================= 今晚爆個股 (p.7-10) =================
    {
        "stock_id": "2330", "stock_name": "台積電", "main_industry": "半導體與設備檢測",
        "sub_industries": ["晶圓代工"],
        "theme_tags": ["產能利用率達97%", "明年Q1先進製程估漲5-10%"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "整體產能利用率達97%！傳明年Q1先進製程漲5-10%",
            "close_price": 2140.0, "est_eps": 110.0, "est_pe": 19.0,
            "content": "外媒估台積電(2330)整體產能利用率達97%，2nm/3nm/5nm供不應求能見度至2027年，傳明年Q1先進製程漲價5%-10%(HPC追加恐有附加費)。3nm占33%、5nm占28%、2nm量產不到一年已貢獻8%，今年資本支出600-640億美元。收2,140元(+0.94%)，估EPS 110元(P/E 19倍)。",
            "key_points": ["2nm已貢獻8%營收，利用率97%", "傳Q1先進製程漲5-10%，估EPS 110元"]
        }
    },
    {
        "stock_id": "2492", "stock_name": "華新科", "main_industry": "被動元件產業",
        "sub_industries": ["MLCC", "晶片電阻"],
        "theme_tags": ["明年AI占比拚30%", "MLCC/電阻擴產逾10%"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "大漲7.42%收224.5元！明年AI占比上看30%、MLCC/電阻擴產逾10%",
            "close_price": 224.5, "est_eps": 15.0, "est_pe": 15.0,
            "content": "華新科(2492)法說指今年AI比重15%-20%、明年目標25%-30%，車用16%-20%，低軌衛星挑戰6%-10%；MLCC與晶片電阻明年擴產10%以上，攜釜屋電機全球車用電阻市占15.5%居第2。收224.5元(+7.42%)，估EPS 15元(P/E 15倍)。",
            "key_points": ["明年AI比重拚25-30%，MLCC/電阻擴產逾10%", "全球車用電阻市占15.5%居第2"]
        }
    },
    {
        "stock_id": "2374", "stock_name": "佳能", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["機器人視覺", "車載鏡頭"],
        "theme_tags": ["獲日系機器人視覺訂單Q1出貨", "與Agility Robotics合作"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "機器人視覺獲日系訂單Q1出貨，攜Agility Robotics攻人形機器人",
            "close_price": 64.3, "est_eps": 3.6, "est_pe": 18.0,
            "content": "佳能(2374)與日本TIER IV合作車載鏡頭已獲採用；機器人視覺獲日系訂單預計2027Q1出貨，並與Agility Robotics開發人形機器人視覺模組。前11月營收117.95億(+34.63%)已超去年全年；無人機模組通過AS9100。收64.3元(+0.78%)，估EPS 3.6元(P/E 18倍)。",
            "key_points": ["機器人視覺2027Q1出貨，前11月+34.63%超去年全年"]
        }
    },
    {
        "stock_id": "6139", "stock_name": "亞翔", "main_industry": "半導體與設備檢測",
        "sub_industries": ["廠務工程", "無塵室"],
        "theme_tags": ["前11月營收1,005億破千億", "明年進軍美國"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "前11月營收1,005億破千億大關！明年赴美設公司、Q3合約負債512億",
            "close_price": 616.0, "est_eps": 61.0, "est_pe": 10.0,
            "content": "亞翔(6139)前11月合併營收1,005億元突破千億，新加坡員工增至逾230人將作為區域培訓基地，確認明年赴美設公司外派；Q3底合約負債512億元(去年同期298億)。收616元(+2.84%)，估EPS 61元(P/E 10倍)。",
            "key_points": ["前11月1,005億破千億、Q3合約負債512億", "估EPS 61元(P/E 10倍)"]
        }
    },
    {
        "stock_id": "6588", "stock_name": "東典光電", "main_industry": "網通/電信與光通訊",
        "sub_industries": ["光通訊濾光片", "先進封裝材料"],
        "theme_tags": ["11月EPS 0.16元轉盈", "攜誠美材切半導體材料"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "11月自結EPS 0.16元轉盈！與誠美材換股攻先進封裝材料",
            "close_price": 90.2, "est_eps": 0.8, "est_pe": 113.0,
            "content": "東典光電(6588)11月淨利500萬、單月EPS 0.16元轉盈；前三季營收2.72億(+130.7%)、EPS 0.61元創近六年新高。與誠美材(4960)換股結盟，利用台南樹谷廠建半導體材料產線。收90.2元(+0.78%)，估EPS 0.8元。",
            "key_points": ["前三季+130.7%，與誠美材結盟攻先進封裝材料"]
        }
    },
    {
        "stock_id": "8150", "stock_name": "南茂", "main_industry": "半導體與設備檢測",
        "sub_industries": ["封測", "記憶體封測"],
        "theme_tags": ["斥資2.278億入股捷創科技7.74%"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "大漲6.53%收62元！斥2.278億入股捷創科技7.74%",
            "close_price": 62.0, "est_eps": 6.0, "est_pe": 10.0,
            "content": "南茂(8150)斥資2.278億參與捷創科技(7810)私募取得7.74%股權，鎖定設備維修優先支援權以紓解工程人力缺口、提升稼動率。收62元(+6.53%)，估EPS 6元(P/E 10倍)。",
            "key_points": ["入股捷創科技7.74%，估EPS 6元(P/E 10倍)"]
        }
    },
    {
        "stock_id": "7810", "stock_name": "捷創科技", "main_industry": "半導體與設備檢測",
        "sub_industries": ["半導體設備維修"],
        "theme_tags": ["獲南茂斥資2.278億私募入股"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "獲南茂參與私募斥2.278億取得7.74%股權，強化設備服務合作",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "半導體設備技術服務廠捷創科技(7810)獲南茂(8150)斥資2.278億元參與私募現增取得7.74%股權，簽署長期服務合約支援記憶體與混合訊號/光通訊測試機台維修。",
            "key_points": ["獲南茂2.278億私募入股7.74%"]
        }
    },
    {
        "stock_id": "1795", "stock_name": "美時", "main_industry": "生技醫療與保健",
        "sub_industries": ["製藥", "眼科"],
        "theme_tags": ["取得韓廠乾眼症新藥泰國獨家授權"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "取得韓廠乾眼症新藥泰國獨家授權，擴充亞洲眼科產品線",
            "close_price": 159.0, "est_eps": 5.0, "est_pe": 32.0,
            "content": "美時(1795)與韓國GL PharmTech簽署乾眼症新藥recoflavone hydrate 5%眼藥水泰國獨家授權與供貨協議(該藥9月已獲韓國核准上市)，繼VIZZ後再強化亞洲創新眼科產品線。收159元(-5.36%)，估EPS 5元。",
            "key_points": ["擴充亞洲眼科版圖，估EPS 5元"]
        }
    },
    {
        "stock_id": "3558", "stock_name": "神準", "main_industry": "網通/電信與光通訊",
        "sub_industries": ["AI伺服器電源", "網通設備"],
        "theme_tags": ["前三季運算營收+124%", "訂單延伸至明年底"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "前三季運算營收+124%，推1,800-3,200W AI電源訂單達明年底",
            "close_price": 126.5, "est_eps": 2.6, "est_pe": 49.0,
            "content": "神準(3558)前三季伺服器與邊緣運算營收年增124%(占比26%→32%)，推1,800~3,200W模組化電源(效率96%)，確定訂單已延伸至2027年底。收126.5元(+3.69%)，估EPS 2.6元。",
            "key_points": ["運算營收+124%，AI電源訂單達2027年底"]
        }
    },
    {
        "stock_id": "4977", "stock_name": "眾達-KY", "main_industry": "網通/電信與光通訊",
        "sub_industries": ["光通訊", "光收發模組"],
        "theme_tags": ["12/29逼近漲停+9.69%", "64G/128G看旺至2030年"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "飆漲9.69%收141.5元！64G/128G光收發模組看旺至2030年",
            "close_price": 141.5, "est_eps": 6.0, "est_pe": 24.0,
            "content": "眾達-KY(4977)法說指博通推抗量子光纖通道交換器及美國CNSA 2.0帶動汰換，64G/128G看旺至2030年；檳城新廠明年H1裝機認證放量，前三季EPS 3.53元超去年全年，CPO預期2028後量產。收141.5元(+9.69%)，估EPS 6元。",
            "key_points": ["博通抗量子交換器帶動，檳城廠明年H1放量", "估EPS 6元(P/E 24倍)"]
        }
    },
    {
        "stock_id": "6706", "stock_name": "惠特", "main_industry": "半導體與設備檢測",
        "sub_industries": ["光通訊測試代工", "半導體設備"],
        "theme_tags": ["砸15億擴光通訊代工產能5倍", "12/29續飆漲停+9.91%"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "砸15億擴光通訊測試代工(產能飆5倍)，明年營收拚倍增！",
            "close_price": None, "est_eps": -3.5, "est_pe": None,
            "content": "惠特(6706)法說宣布砸15億擴光通訊測試代工，月產能由1,200萬套於2028年拉升至6,000-8,000萬套(毛利率30%-50%)；10月自結EPS 0.42元單月轉盈，法人估明年營收挑戰倍增。12/29再飆+9.91%。",
            "key_points": ["砸15億擴光通訊代工逾5倍，10月轉盈EPS 0.42元"]
        }
    },
    {
        "stock_id": "9935", "stock_name": "慶豐富", "main_industry": "傳產製造、營建航運與利基消費",
        "sub_industries": ["居家生活"],
        "theme_tags": ["Q3毛利率31%創高", "創52週新高"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "Q3毛利率31%創高、創52週新高22.25元，估P/E僅9倍",
            "close_price": 22.25, "est_eps": 2.5, "est_pe": 9.0,
            "content": "慶豐富(9935)Q3毛利率攀31%、營益率14%創近年高點(淨利1.33億)，電商與專業市場占比54.5%超越傳統零售。12/29創52週新高22.25元，估EPS 2.5元(P/E 9倍)。",
            "key_points": ["Q3毛利率31%、營益率14%，估EPS 2.5元(P/E 9倍)"]
        }
    },
    {
        "stock_id": "2331", "stock_name": "精英", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["Edge AI無人機", "NB/PC"],
        "theme_tags": ["攜新樂飛推AI機載電腦"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "攜新樂飛推AI機載電腦UANT690，布局Edge AI商用無人機",
            "close_price": None, "est_eps": 0.7, "est_pe": 21.0,
            "content": "精英(2331)推無人載具專用AI機載電腦UANT690(6.4 TOPS、功耗6.5W)，攜新樂飛無人機推動視覺避障/辨識POC。估EPS 0.7元(P/E 21倍)。",
            "key_points": ["推UANT690布局商用無人機Edge AI"]
        }
    },
    {
        "stock_id": "3014", "stock_name": "聯陽", "main_industry": "半導體與設備檢測",
        "sub_industries": ["IC設計", "PQC"],
        "theme_tags": ["EC/SIO導入PQC獲全球第一大PC品牌採用", "明年Q1上市"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "飆漲9.76%！EC/SIO導入PQC獲全球第一大PC品牌採用",
            "close_price": None, "est_eps": 11.0, "est_pe": 12.0,
            "content": "聯陽(3014)嵌入式控制器(EC)與SIO晶片導入後量子密碼(PQC)通過美國NIST驗證，獲全球第一大PC品牌採用預計2027Q1上市。12/29大漲9.76%，估EPS 11元(P/E 12倍)。",
            "key_points": ["PQC晶片獲全球第一大PC品牌採用，2027Q1上市"]
        }
    },
    {
        "stock_id": "6558", "stock_name": "興能高", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["無線充電及電池", "無人機非中電芯"],
        "theme_tags": ["無人載具占比衝65%", "明年3月量產非中電芯", "12/29飆9.82%"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "無人機占比將衝65%，明年3月量產非中電芯、BBU獲電信驗證",
            "close_price": None, "est_eps": -1.6, "est_pe": None,
            "content": "興能高(6558)指2-3年內無人載具占比將增至65%，攜長利科技台南廠明年3月量產非中電芯(第一階段月產5萬顆)，BBU已通過數家電信POC。12/29大漲9.82%，估EPS -1.6元。",
            "key_points": ["明年3月量產非中電芯，BBU通過電信POC"]
        }
    },
    {
        "stock_id": "3257", "stock_name": "虹冠電", "main_industry": "半導體與設備檢測",
        "sub_industries": ["類比IC", "電源管理IC"],
        "theme_tags": ["跨足BBU與低軌衛星PoE/PSE"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "跨足BBU與低軌衛星PoE/PSE，看好明年重返成長",
            "close_price": None, "est_eps": 1.3, "est_pe": 27.0,
            "content": "虹冠電(3257)指記憶體缺貨有望於2027Q3緩和帶動遊戲機回溫，BBU與低軌衛星PoE/PSE新品明年貢獻，前三季EPS 0.96元。估EPS 1.3元(P/E 27倍)。",
            "key_points": ["BBU與低軌衛星PoE/PSE明年發酵"]
        }
    },
    {
        "stock_id": "6535", "stock_name": "順藥", "main_industry": "生技醫療與保健",
        "sub_industries": ["新藥研發", "中風新藥"],
        "theme_tags": ["LT3001獲國家新創獎", "中國2/3期臨床啟動收案"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-今晚爆個股", "category_mentioned": "今晚爆個股"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "中風新藥LT3001獲國家新創獎，中國二/三期無縫橋接啟動收案",
            "close_price": None, "est_eps": -2.5, "est_pe": None,
            "content": "順藥(6535)缺血性腦中風新藥LT3001將用藥窗延至24小時，攜上海醫藥啟動中國2/3期收案(二期預計300人)，明年啟動器械取栓併用臨床搶攻10億美元市場。估EPS -2.5元。",
            "key_points": ["中國2/3期啟動收案，明年啟動取栓併用臨床"]
        }
    },

    # ================= 興櫃搶先爆 & 包打聽快報 (p.11) =================
    {
        "stock_id": "7951", "stock_name": "大易橙", "main_industry": "半導體與設備檢測",
        "sub_industries": ["廠務工程", "興櫃"],
        "theme_tags": ["大咬台積電美/德/台電力訂單", "明年拚賺5股本"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-興櫃搶先爆", "category_mentioned": "興櫃搶先爆"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "大咬台積電全球擴廠電力訂單(含亞利桑那/德國ESMC)，明年拚賺5股本",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "興櫃大易橙(7951)承接台積電中科/竹科寶山/高雄電力工程，取得亞利桑那直接承攬資格並斥905萬美元購工業設施，透過德國子公司拿下ESMC電力設備安裝訂單；另握美光/世界先進/恩智浦合資廠工程，明年挑戰賺5個股本。",
            "key_points": ["手握台積電台/美/德電力訂單，明年挑戰賺5股本"]
        }
    },
    {
        "stock_id": "6549", "stock_name": "景凱", "main_industry": "生技醫療與保健",
        "sub_industries": ["新藥研發", "興櫃"],
        "theme_tags": ["獲Attune無償配股至146.8萬股", "JKB-122 FDA快速通道"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-興櫃搶先爆", "category_mentioned": "興櫃搶先爆"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "獲Attune Biotech無償配股71.8萬股，持股增至146.8萬股",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "景凱(6549)授權夥伴Attune Biotech推進JKB-122臨床(獲FDA快速通道)，近日再無償配發718,445股，總持股增至1,468,445股(參考價值約146.84萬美元)。",
            "key_points": ["持股增至146.8萬股(約146.84萬美元)"]
        }
    },
    {
        "stock_id": "3026", "stock_name": "禾伸堂", "main_industry": "被動元件產業",
        "sub_industries": ["MLCC", "現金增資"],
        "theme_tags": ["現增7,000張每股235元募16.45億", "明年產能增幅達40%"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-包打聽快報", "category_mentioned": "現金增資"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "現增7,000張(每股235元募16.45億)，明年產能增幅可望達40%",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "禾伸堂(3026)董事會決議現增7,000張、每股235元募資16.45億元用於購廠與設備，明年產能增幅可望達40%(認股基準日2027/1/11)。",
            "key_points": ["募資16.45億擴產，明年產能增幅達40%"]
        }
    },
    {
        "stock_id": "7881", "stock_name": "科明", "main_industry": "生技醫療與保健",
        "sub_industries": ["眼科設備", "新股掛牌"],
        "theme_tags": ["12/29掛牌上櫃飆12.74%", "Ziemer飛秒市占約48%"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-包打聽快報", "category_mentioned": "新股掛牌"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "12/29上櫃大漲12.74%！代理Ziemer飛秒市占48%、明年拚雙位數成長",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "眼科設備商科明(7881)12/29掛牌上櫃大漲12.74%；代理Ziemer飛秒白內障設備台灣市占約48%、耗材逾50%，明年引進長延焦段/光調節式人工水晶體拚雙位數成長。",
            "key_points": ["12/29掛牌上櫃，飛秒白內障市占約48%"]
        }
    },

    # ================= 工具機 / 記憶體 / 華山論劍補充 =================
    {
        "stock_id": "1583", "stock_name": "程泰", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["工具機", "AI水冷接頭加工"],
        "theme_tags": ["訂單能見度至2027Q2", "切入減速機與AI水冷接頭加工"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-今晚產業新聞", "category_mentioned": "工具機"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "在手訂單升至13億(B/B>1)，切入機器人減速機與AI水冷接頭加工",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "程泰集團法說表示B/B值均大於1、能見度至2027Q2；程泰(1583)在手訂單升至約13億元，並開發精密研磨切入機器人減速機齒輪與AI伺服器水冷接頭加工。",
            "key_points": ["在手13億、B/B>1，切機器人與AI水冷加工"]
        }
    },
    {
        "stock_id": "1530", "stock_name": "亞崴", "main_industry": "AI伺服器硬體、機構件與周邊",
        "sub_industries": ["工具機"],
        "theme_tags": ["在手訂單增至18億", "能見度至2027Q2"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-今晚產業新聞", "category_mentioned": "工具機"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "在手訂單增至18億元(B/B>1)，能見度看到明年Q2",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "亞崴(1530)法說看好航太/半導體/自動化加工需求，訂單出貨比(B/B)大於1，在手訂單增至18億元、能見度達2027Q2。",
            "key_points": ["在手18億、B/B>1，能見度至2027Q2"]
        }
    },
    {
        "stock_id": "4147", "stock_name": "中裕", "main_industry": "生技醫療與保健",
        "sub_industries": ["新藥研發", "抗愛滋雙抗體"],
        "theme_tags": ["2b期95%有效卻遭誤解跌停"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-華山論劍", "category_mentioned": "華山論劍"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "公布2b期95%有效後遭市場誤解跌停，非投信出貨",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "中裕(4147)昨日公布TMB-365/380臨床2b期95%有效，12/29卻遭市場偏空解讀打入跌停；華山論劍指出籌碼僅為短線資金離場而非投信出貨。",
            "key_points": ["短線資金離場誤殺跌停，觀察國際授權進度"]
        }
    },
    {
        "stock_id": "7734", "stock_name": "印能科技", "main_industry": "半導體與設備檢測",
        "sub_industries": ["先進封裝設備", "千金股"],
        "theme_tags": ["12/29漲停+9.72%"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-華山論劍", "category_mentioned": "華山論劍"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "五千金漲停之一！12/29飆漲9.72%領軍設備族群",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "印能科技(7734)12/29與創意/川湖/富世達/高力並列五檔千金漲停股，終場+9.72%。",
            "key_points": ["12/29五檔漲停千金股之一"]
        }
    },
    {
        "stock_id": "6770", "stock_name": "力積電", "main_industry": "半導體與設備檢測",
        "sub_industries": ["晶圓代工", "成熟製程"],
        "theme_tags": ["成熟製程轉單進行式", "明年Q1傳漲兩成"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-今晚產業新聞", "category_mentioned": "晶圓代工"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "傳明年Q1部分成熟製程漲兩成！直言轉單已是現在進行式",
            "close_price": None, "est_eps": None, "est_pe": None,
            "content": "國際客戶擔憂陸廠供貨轉單台廠，供應鏈傳明年Q1部分成熟製程漲2成(高於先進製程5%-10%)；力積電(6770)直言轉單已是現在進行式，12/29獲三大法人買超12,765張。",
            "key_points": ["受惠轉單與漲價預期，三大法人買12,765張"]
        }
    },
    {
        "stock_id": "7765", "stock_name": "中華資安", "main_industry": "綜合資訊軟體服務",
        "sub_industries": ["資安"],
        "theme_tags": ["12/29創52週新高707元"],
        "classification_entry": {"date": "2026-12-29", "source": "萬寶晚報-創52週新高", "category_mentioned": "創52週新高"},
        "analysis_entry": {
            "date": "2026-12-29", "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
            "title": "強彈64元鎖漲停收707元創52週新高(距低點+228.8%)",
            "close_price": 707.0, "est_eps": None, "est_pe": None,
            "content": "中華資安(7765)昨日重挫後12/29強勢拉漲停+64元收707元創52週新高，距52週低點215元累計大漲228.8%。",
            "key_points": ["漲停收707元創52週新高"]
        }
    },
]

# 組合 batch_36_1229.json
batch_data = {
    "batch_id": "batch_36_1229",
    "created_at": datetime.now().astimezone().isoformat(timespec="seconds"),
    "processed_files": {
        "reports/12月份/萬寶產業報告-1229(萬寶晚報贈品).pdf": {
            "report_date": "2026-12-29",
            "report_type": "萬寶產業報告",
            "main_topic": "IPC工業電腦產業報告：近20日大漲36.3%，投信20日買超3.4萬張",
            "extracted_stocks_count": len(stocks_ind_1229)
        },
        "reports/12月份/萬寶晚報-12_29.pdf": {
            "report_date": "2026-12-29",
            "report_type": "萬寶晚報",
            "main_topic": "年終行情急行軍，上櫃漲幅大於上市！加權大漲904點收38,774點、OTC狂飆4.11%，五千金漲停、CPO/ABF/矽晶圓齊噴",
            "extracted_stocks_count": len(stocks_1229_evening)
        }
    },
    "industries_updates": [
        {
            "main_industry": "AI伺服器硬體、機構件與周邊",
            "wanbao_70_sector": "IPC工業電腦 (35檔, 12/29 +4.0%/近20日+36.3%, 今年+140.4%, 投信20日買3.4萬張, 11月營收490.4億/+44.4%)",
            "sub_categories": {
                "IPC工業電腦": {
                    "description": "35檔(12/29報告)：當日大漲4.0%、近20日狂飆36.3%(今年+140.4%)，成交占比由1.61%升至3.03%排第3；近5日三大法人買3.1萬張(投信+1.7萬/外資+1.3萬)，近20日買6.1萬張(投信+3.4萬)。11月營收490.4億(+44.4%/累計+32.3%)。資安/邊緣AI最強，廣積+235.3%、研華破千億",
                    "stocks": [
                        {"id": "6416", "name": "瑞祺電通", "role": "IPC-資安，近5日+22.7%第1/新高"},
                        {"id": "8050", "name": "廣積", "role": "邊緣AI，11月+235.3%第1/外資買6,103張"},
                        {"id": "7710", "name": "東擎科技", "role": "邊緣AI，累計+84.0%第1"},
                        {"id": "2397", "name": "友通", "role": "創52週新高71.4元"},
                        {"id": "6245", "name": "立端", "role": "IPC-資安，網安占7成/BB值>1.5"},
                        {"id": "3022", "name": "威強電", "role": "11月+98.6%(月增51.8%)"},
                        {"id": "3005", "name": "神基", "role": "投信5日買1.2萬張"},
                        {"id": "6414", "name": "樺漢", "role": "POS機，估EPS 28.0元"},
                        {"id": "6166", "name": "凌華", "role": "邊緣AI，11月+50.7%"},
                        {"id": "8234", "name": "新漢", "role": "11月+95.5%"},
                        {"id": "2395", "name": "研華", "role": "龍頭，11月創高/前11月破千億"},
                        {"id": "5490", "name": "同亨", "role": "POS機，11月+57.0%"},
                        {"id": "4916", "name": "事欣科", "role": "博弈，累計+68.8%"}
                    ],
                    "mentioned_unlisted_or_peers": []
                },
                "靈巧手": {
                    "description": "萬贏家系統新增機器人概念細分類(12/29整理11檔)：大銀微系統(12月+58%)、全球傳動(+56%)、雅特力-KY(+54%)領軍，盟立跨核心零組件與系統整合雙類",
                    "stocks": [
                        {"id": "4760", "name": "勤凱", "role": "材料與晶片，2027估14.6元"},
                        {"id": "6907", "name": "雅特力-KY", "role": "材料與晶片，12/29漲停(+54%)"},
                        {"id": "1597", "name": "直得", "role": "核心零組件，2027估3.3元"},
                        {"id": "2049", "name": "上銀", "role": "核心零組件，投信12月買9,713張"},
                        {"id": "2464", "name": "盟立", "role": "零組件+系統整合，12月+35%"},
                        {"id": "4540", "name": "全球傳動", "role": "核心零組件，12月+56%"},
                        {"id": "4555", "name": "氣立", "role": "核心零組件，2027估1.6元"},
                        {"id": "4576", "name": "大銀微系統", "role": "核心零組件，12月+58%第1"},
                        {"id": "4583", "name": "台灣精銳", "role": "核心零組件，漲23元"},
                        {"id": "7750", "name": "新代", "role": "核心零組件，2027估100元"}
                    ],
                    "mentioned_unlisted_or_peers": []
                }
            },
            "report_entry": {
                "date": "2026-12-29",
                "source_file": "reports/12月份/萬寶產業報告-1229(萬寶晚報贈品).pdf",
                "headline": "IPC工業電腦近20日狂飆36.3%(投信買3.4萬張)！瑞祺電通創高、廣積+235.3%、研華破千億",
                "summary": "IPC35檔12/29續漲4.0%，成交占比急升至3.03%(排第3)；近5日三大法人買3.1萬張、近20日買6.1萬張。研華前11月突破千億(+57.1%/今年+197.2%)，廣積11月+235.3%，瑞祺電通創52週新高(近20日+96.7%)，立端BB值逾1.5。"
            }
        },
        {
            "main_industry": "半導體與設備檢測",
            "wanbao_70_sector": "InP磷化銦 (+8.66%, 295億) / IC設計 (+5.45%, 805億) / 砷化鎵 (+5.11%, 345億) / 設備儀器 (+4.85%, 332億)",
            "report_entry": {
                "date": "2026-12-29",
                "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
                "headline": "矽晶圓全漲停、台積電利用率97%傳Q1漲5-10%！力積電/聯電迎成熟製程轉單",
                "summary": "12/29環球晶/中美晶/台勝科/合晶/嘉晶全漲停；創意/印能領軍五千金漲停，力旺漲160元；傳明年Q1成熟製程漲2成(高於先進製程5%-10%)，力積電/聯電受惠轉單；亞翔前11月1,005億破千億明年進軍美國；南茂斥2.278億入股捷創科技7.74%。"
            }
        },
        {
            "main_industry": "PCB/MB產業",
            "wanbao_70_sector": "PCB/MB產業 (86檔, 12/29 +5.4%, 1,226億)",
            "report_entry": {
                "date": "2026-12-29",
                "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
                "headline": "ABF載板三雄齊鎖漲停！景碩/欣興/南電領軍，主動ETF10日大買華通1萬張",
                "summary": "PCB/MB大漲5.4%(成交1,226億)，ABF載板三雄景碩(+9.97%)/欣興(+9.95%)/南電全漲停，台光電大漲280元；華通大漲8.26%，近10日5檔主動ETF累計加碼10,555張(00992A新建1,900張)。"
            }
        },
        {
            "main_industry": "網通/電信與光通訊",
            "wanbao_70_sector": "光通訊CPO / 網通資安",
            "report_entry": {
                "date": "2026-12-29",
                "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
                "headline": "集邦估2031 AI雷射晶片飆49億顆！華星光/環宇-KY/波若威漲停、眾達飆9.69%",
                "summary": "TrendForce估2031年EML+CW-DFB LD達49.47億顆(CW-DFB CAGR 77%)，激勵華星光/環宇-KY/波若威漲停，眾達-KY飆9.69%；惠特砸15億擴光通訊測試代工產能逾5倍；聯陽EC/SIO PQC晶片獲全球第一大PC品牌採用。"
            }
        },
        {
            "main_industry": "生技醫療與保健",
            "wanbao_70_sector": "生技化工 (224檔, 12/29 +0.94%, 88.81億)",
            "report_entry": {
                "date": "2026-12-29",
                "source_file": "reports/12月份/萬寶晚報-12_29.pdf",
                "headline": "博晟漲停、科明上櫃飆12.74%、仲恩12/30申購！中裕遭誤解跌停",
                "summary": "博晟生醫受惠愛膝康美國授權續漲停；科明(7881)掛牌上櫃大漲12.74%；仲恩生醫(7729)12/30公開申購(1/12上市)；美時獲韓廠乾眼症新藥泰國獨家授權；順藥LT3001中國2/3期收案。中裕遭市場誤解跌停但非投信出貨。"
            }
        }
    ],
    "chips_updates": chips_list,
    "stocks_updates": stocks_ind_1229 + stocks_1229_evening
}

output_path = os.path.join(BATCHES_DIR, "batch_36_1229.json")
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
        "id": "trend_20261229_01",
        "date": "2026-12-29",
        "category": "資金與籌碼結構",
        "title": "利空出盡！台股狂飆904點收38,774點(OTC飆4.11%)，外資大買224億、五千金/ABF三雄/矽晶圓全面漲停",
        "countries": ["台灣", "美國"],
        "source_org": "萬寶晚報頭版 / 華山論劍 / 今晚HOT NEWS",
        "impact_horizon": "2026 Q4 - 2027 Q1",
        "sentiment": "強勢反攻（上市832家上漲/40家漲停、上櫃623家上漲/46家漲停，月K下影線3,927點大於黑K實體2,344點確立支撐）",
        "topic_thread": "晶片出口管制法案利空出盡、年終作帳急行軍與全球股票基金大回流",
        "affected_industries": ["半導體與設備檢測", "PCB/MB產業", "網通/電信與光通訊", "AI伺服器硬體、機構件與周邊"],
        "related_stocks": [
            {"id": "2330", "name": "台積電", "type": "台股"},
            {"id": "3443", "name": "創意", "type": "台股"},
            {"id": "2059", "name": "川湖", "type": "台股"},
            {"id": "3037", "name": "欣興", "type": "台股"},
            {"id": "8046", "name": "南電", "type": "台股"},
            {"id": "3189", "name": "景碩", "type": "台股"},
            {"id": "6488", "name": "環球晶", "type": "台股"}
        ],
        "summary": "外資券商評估市場對晶片出口管制法案過度反應，ASML(+4.28%)領軍費半收漲0.84%；LSEG統計上週全球股票基金淨流入543.9億美元創11/18以來新高(美股基金淨流入344.5億)。台股12/29大漲904.1點(+2.39%)收38,774.44點(量5,271.72億)、OTC狂飆4.11%！三大法人集中合計買超378億(外資+224/投信+81/自營+73)、櫃買+68億；創意/川湖/印能/富世達/高力五千金漲停，ABF三雄/矽晶圓五虎/CPO三雄齊亮燈。封關前剩2日，月K下影線3,927點已遠大於實體2,344點。",
        "source_pdf": "reports/12月份/萬寶晚報-12_29.pdf",
        "source_page": "p.1-2, p.6"
    },
    {
        "id": "trend_20261229_02",
        "date": "2026-12-29",
        "category": "科技與產業創新",
        "title": "成熟製程傳Q1漲2成(高於台積電5-10%)！長鑫移出美軍黑名單衝擊記憶體預期；集邦估2031 AI雷射晶片飆49億顆",
        "countries": ["美國", "中國", "台灣"],
        "source_org": "萬寶晚報 今晚產業新聞 / 今晚爆個股",
        "impact_horizon": "2027 - 2031",
        "sentiment": "結構分化（晶圓代工/光通訊長多，記憶體Q1面臨NAND反轉跌3-8%與長鑫擴產變數）",
        "topic_thread": "晶圓代工漲價潮、長鑫移除黑名單、記憶體Q1報價分歧與AI雷射晶片",
        "affected_industries": ["半導體與設備檢測", "網通/電信與光通訊"],
        "related_stocks": [
            {"id": "2330", "name": "台積電", "type": "台股"},
            {"id": "6770", "name": "力積電", "type": "台股"},
            {"id": "2303", "name": "聯電", "type": "台股"},
            {"id": "2408", "name": "南亞科", "type": "台股"},
            {"id": "4977", "name": "眾達-KY", "type": "台股"},
            {"id": "6706", "name": "惠特", "type": "台股"}
        ],
        "summary": "外媒估台積電利用率達97%傳Q1先進製程漲5%-10%(2nm已貢獻8%)；成熟製程因轉單效應傳Q1漲兩成，力積電/聯電受惠。美防部將長鑫移出1260H軍企黑名單(商務部管制仍在)，美光跌1.81%；集邦估2027Q1一般DRAM漲幅收斂至3%-8%、NAND反轉跌3%-8%。光通訊方面，集邦估2031年EML(8.76億顆, CAGR 42%)與CW-DFB(40.71億顆, CAGR 77%)需求合計上看49億顆。",
        "source_pdf": "reports/12月份/萬寶晚報-12_29.pdf",
        "source_page": "p.6-7"
    },
    {
        "id": "trend_20261229_03",
        "date": "2026-12-29",
        "category": "科技與產業創新",
        "title": "IPC工業電腦近20日狂飆36.3%(投信買3.4萬張)！11月營收490.4億(+44.4%)，研華破千億、瑞祺電通創高",
        "countries": ["台灣"],
        "source_org": "萬寶產業報告-IPC工業電腦",
        "impact_horizon": "2026 Q4 - 2027",
        "sentiment": "強勢多頭（近20日大漲36.3%、今年+140.4%，成交占比倍增至3.03%排第3，投信與外資同步大買）",
        "topic_thread": "IPC工業電腦、資安/邊緣AI與機器人靈巧手概念爆發",
        "affected_industries": ["AI伺服器硬體、機構件與周邊", "網通/電信與光通訊"],
        "related_stocks": [
            {"id": "2395", "name": "研華", "type": "台股"},
            {"id": "6416", "name": "瑞祺電通", "type": "台股"},
            {"id": "8050", "name": "廣積", "type": "台股"},
            {"id": "6245", "name": "立端", "type": "台股"},
            {"id": "3022", "name": "威強電", "type": "台股"},
            {"id": "4576", "name": "大銀微系統", "type": "台股"}
        ],
        "summary": "12/29 IPC工業電腦35檔當日大漲4.0%、近20日飆36.3%(今年+140.4%)，成交占比急升至3.03%(遠高於20日均值1.61%)。近20日法人買超6.1萬張(投信+3.4萬/外資+1.9萬)；11月營收490.4億(+44.4%)，廣積+235.3%、研華破千億(+57.1%)、瑞祺電通近20日+96.7%創高。萬贏家同步新增「靈巧手」11檔概念股(大銀微系統12月+58%居首)。",
        "source_pdf": "reports/12月份/萬寶產業報告-1229(萬寶晚報贈品).pdf",
        "source_page": "p.1-4 / 晚報p.5"
    },
    {
        "id": "trend_20261229_04",
        "date": "2026-12-29",
        "category": "資金與籌碼結構",
        "title": "主動ETF近10日狂買華通10,555張、力旺連5買！東方匯理調查台灣ETF持有率61%全球稱冠",
        "countries": ["台灣", "全球"],
        "source_org": "萬寶晚報 ETF Watch / 包打聽快報",
        "impact_horizon": "2026 Q4 - 2027 Q1",
        "sentiment": "偏多集中（外資反手大買00406A 8.4萬張，主動ETF鎖定華通/力旺/鴻海/宏碁，但載板仍以少數基金回補為主）",
        "topic_thread": "主動型ETF加碼華通與力旺、台灣ETF滲透率全球第一",
        "affected_industries": ["PCB/MB產業", "半導體與設備檢測", "AI伺服器硬體、機構件與周邊"],
        "related_stocks": [
            {"id": "2313", "name": "華通", "type": "台股"},
            {"id": "3529", "name": "力旺", "type": "台股"},
            {"id": "2353", "name": "宏碁", "type": "台股"},
            {"id": "2317", "name": "鴻海", "type": "台股"},
            {"id": "3037", "name": "欣興", "type": "台股"},
            {"id": "3702", "name": "大聯大", "type": "台股"}
        ],
        "summary": "12/29主動ETF(納入22/27檔)：近10日(12/15-12/29)已有5檔加碼華通10,555張(為前期3.3倍，00991A買5,300張、今日00992A新建1,900張)；力旺連5日獲加碼498張(00406A兩日200→527張)。宏碁獲單一主動ETF新建9,877張；外資昨賣00406A 1.35萬張今反手大買8.4萬張！另東方匯理全球26國調查，台灣投資人ETF持有率達61%居全球之冠(全球平均31%)。",
        "source_pdf": "reports/12月份/萬寶晚報-12_29.pdf",
        "source_page": "p.11, p.16-17"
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
