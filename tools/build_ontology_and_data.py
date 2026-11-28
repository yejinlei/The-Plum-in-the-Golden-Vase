#!/usr/bin/env python3
"""
基於已抓取的公版《金瓶梅》語料（萬曆詞話本 + 崇禎繡像本），構建《金瓶梅》專屬結構化數據與 OWL 2 DL 本體：
1. 生成 data/jpm-data.js（版本、百回雙版本回目、70+ 核心人物及正文真實提及次數、36 處清河與運河地理／宅第空間、24 項關鍵宴飲／官司／商貿大事）
2. 生成 jpm-ontology.ttl（OWL 2 DL 本體規範，前綴 jpm:，與頁面數據同源）
"""
import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
TEXTS_DIR = ROOT / "texts"

# 核心人物定義（含角色類 owlClass、稱謂/字號、所屬宅第/圈層、身份、籍貫、別名用於統計全文出現次數）
PERSONS_SPEC = [
    # 西門府內宅
    {"id":"p1","name":"西門慶","alias":["西門慶","大官人"],"style":"四泉","household":"西門府內宅","role":"宅主／理刑千戶","owlClass":"Master","nativePlace":"山東清河縣"},
    {"id":"p2","name":"吳月娘","alias":["月娘","吳月娘"],"style":"正室大娘","household":"西門府內宅","role":"正妻","owlClass":"WifeConcubine","nativePlace":"清河左衛吳千戶家"},
    {"id":"p3","name":"李嬌兒","alias":["李嬌兒","嬌兒"],"style":"二娘","household":"西門府內宅","role":"二房妾室（出身麗春院）","owlClass":"WifeConcubine","nativePlace":"清河縣麗春院"},
    {"id":"p4","name":"孟玉樓","alias":["玉樓","孟玉樓"],"style":"三娘","household":"西門府內宅","role":"三房妾室（原楊家寡婦）","owlClass":"WifeConcubine","nativePlace":"清河縣南街"},
    {"id":"p5","name":"孫雪娥","alias":["雪娥","孫雪娥"],"style":"四娘","household":"西門府內宅","role":"四房妾室（掌廚房）","owlClass":"WifeConcubine","nativePlace":"清河縣"},
    {"id":"p6","name":"潘金蓮","alias":["金蓮","潘金蓮","五娘"],"style":"五娘","household":"西門府內宅","role":"五房妾室（原武大妻）","owlClass":"WifeConcubine","nativePlace":"清河縣南門外"},
    {"id":"p7","name":"李瓶兒","alias":["瓶兒","李瓶兒","六娘"],"style":"六娘","household":"西門府內宅","role":"六房妾室（原花子虛妻）","owlClass":"WifeConcubine","nativePlace":"東京開封（原梁中書妾）"},
    {"id":"p8","name":"龐春梅","alias":["春梅","龐春梅"],"style":"周守備夫人","household":"西門府內宅","role":"潘金蓮房大丫鬟→守備夫人","owlClass":"MaidServant","nativePlace":"清河縣"},
    {"id":"p9","name":"陳經濟","alias":["經濟","敬濟","陳經濟","陳敬濟"],"style":"姑爺","household":"西門府內宅","role":"西門大姐夫婿（東京陳洪之子）","owlClass":"Master","nativePlace":"東京開封"},
    {"id":"p10","name":"西門大姐","alias":["大姐","西門大姐"],"style":"長女","household":"西門府內宅","role":"西門慶原配陳氏所生女","owlClass":"WifeConcubine","nativePlace":"清河縣"},
    {"id":"p11","name":"官哥","alias":["官哥"],"style":"長子","household":"西門府內宅","role":"西門慶與李瓶兒之子（早夭）","owlClass":"Master","nativePlace":"清河縣"},
    {"id":"p12","name":"孝哥","alias":["孝哥","明悟"],"style":"遺腹子","household":"西門府內宅","role":"吳月娘所生子→永福寺出家","owlClass":"Master","nativePlace":"清河縣"},

    # 府中僕從與丫鬟
    {"id":"p13","name":"玳安","alias":["玳安","西門安"],"style":"小廝頭","household":"府中僕從與家人","role":"西門慶貼身小廝→繼承家業","owlClass":"MaidServant","nativePlace":"清河縣"},
    {"id":"p14","name":"來旺","alias":["來旺"],"style":"家人","household":"府中僕從與家人","role":"西門府家人（宋惠蓮夫）","owlClass":"MaidServant","nativePlace":"清河縣"},
    {"id":"p15","name":"宋惠蓮","alias":["惠蓮","宋惠蓮"],"style":"來旺妻","household":"府中僕從與家人","role":"廚娘（與西門慶私通後自縊）","owlClass":"MaidServant","nativePlace":"清河縣"},
    {"id":"p16","name":"平安","alias":["平安"],"style":"小廝","household":"府中僕從與家人","role":"看門小廝","owlClass":"MaidServant","nativePlace":"清河縣"},
    {"id":"p17","name":"琴童","alias":["琴童"],"style":"小廝","household":"府中僕從與家人","role":"西門府小廝","owlClass":"MaidServant","nativePlace":"清河縣"},
    {"id":"p18","name":"畫童","alias":["畫童"],"style":"小廝","household":"府中僕從與家人","role":"書房小廝","owlClass":"MaidServant","nativePlace":"清河縣"},
    {"id":"p19","name":"書童","alias":["書童"],"style":"小廝","household":"府中僕從與家人","role":"書房小廝（原蘇州人）","owlClass":"MaidServant","nativePlace":"蘇州"},
    {"id":"p20","name":"秋菊","alias":["秋菊"],"style":"丫鬟","household":"府中僕從與家人","role":"潘金蓮房粗使丫鬟","owlClass":"MaidServant","nativePlace":"清河縣"},
    {"id":"p21","name":"小玉","alias":["小玉"],"style":"丫鬟","household":"府中僕從與家人","role":"吳月娘貼身丫鬟（後嫁玳安）","owlClass":"MaidServant","nativePlace":"清河縣"},
    {"id":"p22","name":"迎春","alias":["迎春"],"style":"丫鬟","household":"府中僕從與家人","role":"李瓶兒房大丫鬟","owlClass":"MaidServant","nativePlace":"清河縣"},
    {"id":"p23","name":"繡春","alias":["繡春"],"style":"丫鬟","household":"府中僕從與家人","role":"李瓶兒房丫鬟","owlClass":"MaidServant","nativePlace":"清河縣"},
    {"id":"p24","name":"蘭香","alias":["蘭香"],"style":"丫鬟","household":"府中僕從與家人","role":"孟玉樓房丫鬟","owlClass":"MaidServant","nativePlace":"清河縣"},
    {"id":"p25","name":"如意兒","alias":["如意兒"],"style":"奶娘","household":"府中僕從與家人","role":"官哥奶娘（瓶兒死後得寵）","owlClass":"MaidServant","nativePlace":"清河縣"},
    {"id":"p26","name":"來興","alias":["來興"],"style":"家人","household":"府中僕從與家人","role":"買辦家人","owlClass":"MaidServant","nativePlace":"清河縣"},

    # 十弟兄幫閒圈
    {"id":"p27","name":"應伯爵","alias":["伯爵","應伯爵"],"style":"光侯","household":"十弟兄幫閒圈","role":"幫閒頭領・綢緞鋪破落戶","owlClass":"SwornBrother","nativePlace":"清河縣"},
    {"id":"p28","name":"謝希大","alias":["希大","謝希大"],"style":"子純","household":"十弟兄幫閒圈","role":"幫閒弟兄（清河衛千戶後裔）","owlClass":"SwornBrother","nativePlace":"清河縣"},
    {"id":"p29","name":"花子虛","alias":["子虛","花子虛"],"style":"花二哥","household":"十弟兄幫閒圈","role":"花太監姪兒・李瓶兒前夫","owlClass":"SwornBrother","nativePlace":"清河縣"},
    {"id":"p30","name":"祝實念","alias":["祝實念","實念"],"style":"祝麻子","household":"十弟兄幫閒圈","role":"十弟兄之一","owlClass":"SwornBrother","nativePlace":"清河縣"},
    {"id":"p31","name":"孫天化","alias":["孫天化","天化"],"style":"孫寡嘴","household":"十弟兄幫閒圈","role":"十弟兄之一","owlClass":"SwornBrother","nativePlace":"清河縣"},
    {"id":"p32","name":"吳典恩","alias":["吳典恩","典恩"],"style":"吳二哥","household":"十弟兄幫閒圈","role":"陰陽生→驛丞","owlClass":"SwornBrother","nativePlace":"清河縣"},
    {"id":"p33","name":"常峙節","alias":["常峙節","峙節"],"style":"常二哥","household":"十弟兄幫閒圈","role":"十弟兄之一（居貧守分）","owlClass":"SwornBrother","nativePlace":"清河縣"},
    {"id":"p34","name":"白賚光","alias":["白賚光","賚光"],"style":"白皇親","household":"十弟兄幫閒圈","role":"十弟兄之一","owlClass":"SwornBrother","nativePlace":"清河縣"},
    {"id":"p35","name":"卜志道","alias":["卜志道"],"style":"卜兄弟","household":"十弟兄幫閒圈","role":"十弟兄之一（早卒）","owlClass":"SwornBrother","nativePlace":"清河縣"},

    # 蔡京相府與官場
    {"id":"p36","name":"蔡京","alias":["蔡京","蔡太師"],"style":"元長","household":"蔡京相府與官場","role":"當朝太師（西門慶義父）","owlClass":"Official","nativePlace":"東京開封"},
    {"id":"p37","name":"翟謙","alias":["翟謙","翟管家"],"style":"雲峰","household":"蔡京相府與官場","role":"蔡京相府管家（關鍵中間人）","owlClass":"Official","nativePlace":"東京開封"},
    {"id":"p38","name":"周秀","alias":["周守備","周秀"],"style":"南軒","household":"蔡京相府與官場","role":"濟南兵馬守備→統制（娶春梅）","owlClass":"Official","nativePlace":"山東清河"},
    {"id":"p39","name":"夏延齡","alias":["夏提刑","夏延齡"],"style":"龍溪","household":"蔡京相府與官場","role":"山東提刑所正千戶（西門慶同僚）","owlClass":"Official","nativePlace":"山東"},
    {"id":"p40","name":"何永壽","alias":["何千戶","何永壽"],"style":"藍溪","household":"蔡京相府與官場","role":"山東提刑所副千戶","owlClass":"Official","nativePlace":"東京"},
    {"id":"p41","name":"荊忠","alias":["荊都監","荊忠"],"style":"南崗","household":"蔡京相府與官場","role":"山東兵馬都監","owlClass":"Official","nativePlace":"山東"},
    {"id":"p42","name":"宋喬年","alias":["宋御史","宋喬年"],"style":"松原","household":"蔡京相府與官場","role":"山東巡按御史","owlClass":"Official","nativePlace":"東京"},
    {"id":"p43","name":"蔡蘊","alias":["蔡狀元","蔡蘊"],"style":"一泉","household":"蔡京相府與官場","role":"兩淮巡鹽御史（新科狀元）","owlClass":"Official","nativePlace":"東京"},
    {"id":"p44","name":"安忱","alias":["安進士","安忱"],"style":"鳳山","household":"蔡京相府與官場","role":"工部主事","owlClass":"Official","nativePlace":"東京"},
    {"id":"p45","name":"林太太","alias":["林太太"],"style":"王招宣妻","household":"蔡京相府與官場","role":"王招宣府遺孀（與西門慶私通）","owlClass":"Official","nativePlace":"清河縣"},
    {"id":"p46","name":"陳文昭","alias":["陳文昭"],"style":"東平府尹","household":"蔡京相府與官場","role":"東平府清官知府","owlClass":"Official","nativePlace":"東平府"},

    # 商鋪與夥計
    {"id":"p47","name":"韓道國","alias":["韓道國","韓夥計"],"style":"韓二","household":"西門商鋪與夥計","role":"緞子鋪大夥計（王六兒夫）","owlClass":"Merchant","nativePlace":"清河縣"},
    {"id":"p48","name":"王六兒","alias":["王六兒"],"style":"韓嫂子","household":"西門商鋪與夥計","role":"韓道國妻（西門慶外室）","owlClass":"Merchant","nativePlace":"清河縣獅子街"},
    {"id":"p49","name":"傅自新","alias":["傅夥計","傅自新"],"style":"傅之新","household":"西門商鋪與夥計","role":"生藥鋪總管夥計","owlClass":"Merchant","nativePlace":"清河縣"},
    {"id":"p50","name":"賁四","alias":["賁四"],"style":"賁地傳","household":"西門商鋪與夥計","role":"絨線鋪掌櫃・匠作","owlClass":"Merchant","nativePlace":"清河縣"},
    {"id":"p51","name":"來保","alias":["來保"],"style":"大管家","household":"西門商鋪與夥計","role":"西門府核心管家兼採辦","owlClass":"Merchant","nativePlace":"清河縣"},
    {"id":"p52","name":"崔本","alias":["崔本"],"style":"崔大哥","household":"西門商鋪與夥計","role":"湖州採辦夥計","owlClass":"Merchant","nativePlace":"清河縣"},
    {"id":"p53","name":"喬大戶","alias":["喬大戶","喬五"],"style":"喬皇親","household":"西門商鋪與夥計","role":"清河富商（與西門府結親）","owlClass":"Merchant","nativePlace":"清河縣"},
    {"id":"p54","name":"苗青","alias":["苗青"],"style":"揚州惡僕","household":"西門商鋪與夥計","role":"謀財殺主行賄西門慶者","owlClass":"Merchant","nativePlace":"揚州"},
    {"id":"p55","name":"韓愛姐","alias":["愛姐","韓愛姐"],"style":"韓道國女","household":"西門商鋪與夥計","role":"入蔡府為妾→臨清愛慕陳經濟","owlClass":"Courtesan","nativePlace":"清河縣"},

    # 勾欄院落
    {"id":"p56","name":"李桂姐","alias":["桂姐","李桂姐"],"style":"三媽女","household":"勾欄院落與樂戶","role":"麗春院名妓（李嬌兒姪女）","owlClass":"Courtesan","nativePlace":"清河縣麗春院"},
    {"id":"p57","name":"吳銀兒","alias":["銀兒","吳銀兒"],"style":"吳家院","household":"勾欄院落與樂戶","role":"吳家院名妓（認李瓶兒為乾娘）","owlClass":"Courtesan","nativePlace":"清河縣"},
    {"id":"p58","name":"鄭愛月","alias":["愛月","鄭愛月"],"style":"鄭家院","household":"勾欄院落與樂戶","role":"鄭家院名妓（機敏善交際）","owlClass":"Courtesan","nativePlace":"清河縣"},
    {"id":"p59","name":"鄭愛香","alias":["愛香","鄭愛香"],"style":"鄭家院","household":"勾欄院落與樂戶","role":"鄭愛月姊","owlClass":"Courtesan","nativePlace":"清河縣"},
    {"id":"p60","name":"李銘","alias":["李銘"],"style":"樂工","household":"勾欄院落與樂戶","role":"麗春院樂工・小優","owlClass":"Courtesan","nativePlace":"清河縣"},

    # 僧道尼庵與三姑六婆
    {"id":"p61","name":"王婆","alias":["王婆"],"style":"王乾娘","household":"僧道尼庵與三姑六婆","role":"紫石街茶坊媒婆","owlClass":"Matchmaker","nativePlace":"清河縣紫石街"},
    {"id":"p62","name":"薛嫂","alias":["薛嫂"],"style":"薛媒婆","household":"僧道尼庵與三姑六婆","role":"牙婆・官媒（說合孟玉樓等）","owlClass":"Matchmaker","nativePlace":"清河縣"},
    {"id":"p63","name":"文嫂","alias":["文嫂"],"style":"文媒婆","household":"僧道尼庵與三姑六婆","role":"串門媒婆（牽線林太太）","owlClass":"Matchmaker","nativePlace":"清河縣"},
    {"id":"p64","name":"薛姑子","alias":["薛姑子"],"style":"尼姑","household":"僧道尼庵與三姑六婆","role":"觀音庵尼姑・宣卷講經","owlClass":"Cleric","nativePlace":"清河縣"},
    {"id":"p65","name":"王姑子","alias":["王姑子"],"style":"尼姑","household":"僧道尼庵與三姑六婆","role":"尼姑（與薛姑子爭寵內宅）","owlClass":"Cleric","nativePlace":"清河縣"},
    {"id":"p66","name":"吳道官","alias":["吳道官"],"style":"道錄司","household":"僧道尼庵與三姑六婆","role":"玉皇廟道士（西門慶結義場主）","owlClass":"Cleric","nativePlace":"清河縣"},
    {"id":"p67","name":"胡僧","alias":["胡僧"],"style":"梵僧","household":"僧道尼庵與三姑六婆","role":"永福寺異域僧人（贈房中藥）","owlClass":"Cleric","nativePlace":"西域"},
    {"id":"p68","name":"普淨禪師","alias":["普淨"],"style":"高僧","household":"僧道尼庵與三姑六婆","role":"永福寺禪師（百回超度幻化孝哥）","owlClass":"Cleric","nativePlace":"五臺山→永福寺"},
    {"id":"p69","name":"吳神仙","alias":["吳神仙"],"style":"相士","household":"僧道尼庵與三姑六婆","role":"雲遊相士（二十九回總預言）","owlClass":"Cleric","nativePlace":"江湖"},

    # 清河親戚與鄰里
    {"id":"p70","name":"武大","alias":["武大","武大郎"],"style":"武植","household":"清河親戚與鄰里","role":"炊餅小販（潘金蓮前夫）","owlClass":"Merchant","nativePlace":"陽穀縣→清河縣"},
    {"id":"p71","name":"武松","alias":["武松","武二"],"style":"行者","household":"清河親戚與鄰里","role":"清河都頭→二龍山好漢（手刃金蓮）","owlClass":"Official","nativePlace":"清河縣"},
    {"id":"p72","name":"吳鎧","alias":["吳大舅","吳鎧"],"style":"大舅","household":"清河親戚與鄰里","role":"吳月娘長兄・清河左衛指揮","owlClass":"Official","nativePlace":"清河縣"},
    {"id":"p73","name":"張二官","alias":["張二官"],"style":"張官人","household":"清河親戚與鄰里","role":"清河富豪（西門慶死後頂補官缺納嬌兒）","owlClass":"Master","nativePlace":"清河縣"},
    {"id":"p74","name":"蔣竹山","alias":["蔣竹山","竹山"],"style":"太醫","household":"清河親戚與鄰里","role":"清河醫生（曾贅婿李瓶兒）","owlClass":"Merchant","nativePlace":"清河縣"},
    {"id":"p75","name":"李衙內","alias":["李衙內"],"style":"通判子","household":"清河親戚與鄰里","role":"嚴州知縣之子（娶孟玉樓）","owlClass":"Official","nativePlace":"嚴州"},
]

# 地理與空間（36處：兼具宏觀運河城市坐標與清河縣／西門府微觀空間）
PLACES_SPEC = [
    {"id":"pl1","name":"清河縣","level":"縣城（核心舞台）","owlClass":"Prefecture","modernLocation":"河北清河／山東臨清一帶","coord":[115.67,37.07]},
    {"id":"pl2","name":"東京開封","level":"都城","owlClass":"Prefecture","modernLocation":"河南開封","coord":[114.31,34.80]},
    {"id":"pl3","name":"東平府","level":"府治","owlClass":"Prefecture","modernLocation":"山東東平","coord":[116.47,35.93]},
    {"id":"pl4","name":"臨清碼頭","level":"運河鈔關","owlClass":"Prefecture","modernLocation":"山東臨清","coord":[115.71,36.84]},
    {"id":"pl5","name":"陽穀縣","level":"縣城","owlClass":"Prefecture","modernLocation":"山東陽穀","coord":[115.79,36.11]},
    {"id":"pl6","name":"景陽岡","level":"山崗","owlClass":"Prefecture","modernLocation":"山東陽穀張秋鎮","coord":[115.96,36.10]},
    {"id":"pl7","name":"揚州","level":"鹽業重鎮","owlClass":"Prefecture","modernLocation":"江蘇揚州","coord":[119.41,32.39]},
    {"id":"pl8","name":"湖州","level":"絲綢產地","owlClass":"Prefecture","modernLocation":"浙江湖州","coord":[120.09,30.89]},
    {"id":"pl9","name":"蘇州","level":"江南都會","owlClass":"Prefecture","modernLocation":"江蘇蘇州","coord":[120.58,31.30]},
    {"id":"pl10","name":"杭州","level":"江南都會","owlClass":"Prefecture","modernLocation":"浙江杭州","coord":[120.15,30.28]},
    {"id":"pl11","name":"泰安州（岱嶽）","level":"進香聖地","owlClass":"Prefecture","modernLocation":"山東泰安泰山","coord":[117.09,36.20]},
    {"id":"pl12","name":"徐州","level":"配所／重鎮","owlClass":"Prefecture","modernLocation":"江蘇徐州","coord":[117.28,34.20]},
    {"id":"pl13","name":"孟州","level":"配所","owlClass":"Prefecture","modernLocation":"河南孟州","coord":[112.79,34.91]},
    {"id":"pl14","name":"濟南府","level":"省城","owlClass":"Prefecture","modernLocation":"山東濟南","coord":[117.12,36.65]},
    {"id":"pl15","name":"嚴州府","level":"府治","owlClass":"Prefecture","modernLocation":"浙江建德梅城","coord":[119.50,29.54]},
    {"id":"pl16","name":"滄州","level":"州治","owlClass":"Prefecture","modernLocation":"河北滄州","coord":[116.84,38.30]},
    {"id":"pl17","name":"西門府正廳與後院","level":"宅第核心","owlClass":"Residence","modernLocation":"清河縣大街（小說空間）","coord":[115.68,37.08]},
    {"id":"pl18","name":"翡翠軒","level":"園林樓閣","owlClass":"Residence","modernLocation":"西門府花園內","coord":[115.69,37.09]},
    {"id":"pl19","name":"藏春塢","level":"園林秘室","owlClass":"Residence","modernLocation":"西門府花園雪洞","coord":[115.69,37.07]},
    {"id":"pl20","name":"葡萄架","level":"園林景點","owlClass":"Residence","modernLocation":"西門府花園","coord":[115.70,37.08]},
    {"id":"pl21","name":"卷棚與荷花池","level":"宴飲園林","owlClass":"Residence","modernLocation":"西門府花園","coord":[115.68,37.06]},
    {"id":"pl22","name":"紫石街武大宅","level":"民居","owlClass":"Residence","modernLocation":"清河縣紫石街","coord":[115.65,37.06]},
    {"id":"pl23","name":"獅子街花家宅與燈市","level":"宅第街市","owlClass":"Residence","modernLocation":"清河縣獅子街","coord":[115.66,37.09]},
    {"id":"pl24","name":"周守備府","level":"官邸","owlClass":"Residence","modernLocation":"清河縣守備署","coord":[115.72,37.10]},
    {"id":"pl25","name":"王招宣府","level":"勳貴宅第","owlClass":"Residence","modernLocation":"清河縣","coord":[115.64,37.08]},
    {"id":"pl26","name":"蔡京太師府","level":"相府","owlClass":"Residence","modernLocation":"東京開封","coord":[114.32,34.81]},
    {"id":"pl27","name":"西門生藥鋪","level":"商鋪","owlClass":"Shop","modernLocation":"清河縣大街西門府門面","coord":[115.67,37.08]},
    {"id":"pl28","name":"獅子街緞子鋪","level":"商鋪","owlClass":"Shop","modernLocation":"清河縣獅子街","coord":[115.66,37.08]},
    {"id":"pl29","name":"解當鋪與絨線鋪","level":"商鋪","owlClass":"Shop","modernLocation":"清河縣大街","coord":[115.68,37.07]},
    {"id":"pl30","name":"王婆茶坊","level":"茶肆","owlClass":"Shop","modernLocation":"清河縣紫石街","coord":[115.65,37.06]},
    {"id":"pl31","name":"獅子樓","level":"酒樓","owlClass":"Shop","modernLocation":"清河縣獅子街","coord":[115.66,37.10]},
    {"id":"pl32","name":"麗春院","level":"勾欄院落","owlClass":"Brothel","modernLocation":"清河縣勾欄巷","coord":[115.64,37.05]},
    {"id":"pl33","name":"鄭家院・吳家院","level":"勾欄院落","owlClass":"Brothel","modernLocation":"清河縣勾欄巷","coord":[115.63,37.05]},
    {"id":"pl34","name":"永福寺","level":"佛寺（結局舞台）","owlClass":"Temple","modernLocation":"清河縣城外","coord":[115.74,37.05]},
    {"id":"pl35","name":"玉皇廟","level":"道觀（結義之所）","owlClass":"Temple","modernLocation":"清河縣城外","coord":[115.62,37.10]},
    {"id":"pl36","name":"觀音庵與泰山碧霞宮","level":"尼庵道觀","owlClass":"Temple","modernLocation":"清河縣／泰山","coord":[117.10,36.25]},
]

# 關鍵宴飲・銀兩交易・官司公案（對標三國戰役錄的《金瓶梅》特色維度：世情大事錄）
AFFAIRS_SPEC = [
    {"id":"af1","name":"玉皇廟熱結十弟兄","kind":"宴飲","owlClass":"Banquet","chapter":1,"placeIds":["pl35"],"silver":"十人份子銀數兩","result":"西門慶建立清河幫閒社交核心","keyPersonIds":["p1","p27","p28","p29"]},
    {"id":"af2","name":"王婆茶坊十件挨光與鴆殺武大案","kind":"官司公案","owlClass":"Litigation","chapter":5,"placeIds":["pl22","pl30"],"silver":"賄賂何九叔銀十兩、縣衙打點銀數十兩","result":"武大被害，武松告狀被駁，埋下八十七回血債","keyPersonIds":["p1","p6","p61","p70","p71"]},
    {"id":"af3","name":"武松獅子樓誤殺李外傳案","kind":"官司公案","owlClass":"Litigation","chapter":10,"placeIds":["pl31","pl3"],"silver":"西門慶疏通官府上下打點","result":"武松刺配孟州，西門慶暫脫大禍","keyPersonIds":["p71","p1","p46"]},
    {"id":"af4","name":"花子虛分家涉訟與李瓶兒過牆運財","kind":"銀兩交易","owlClass":"Transaction","chapter":14,"placeIds":["pl23","pl17"],"silver":"暗渡白銀三千兩、珠寶器玩無算","result":"花子虛氣死，資財成為西門慶擴建花園資本","keyPersonIds":["p1","p7","p29"]},
    {"id":"af5","name":"元宵獅子街燈市宴飲","kind":"宴飲","owlClass":"Banquet","chapter":15,"placeIds":["pl23"],"silver":"席面燈火果酒數十兩","result":"西門妻妾與李瓶兒共賞燈市，世俗繁華之極致","keyPersonIds":["p1","p2","p4","p6","p7"]},
    {"id":"af6","name":"東京行賄蔡京消弭楊戩案波及","kind":"銀兩交易","owlClass":"Transaction","chapter":17,"placeIds":["pl2","pl26"],"silver":"白銀五百兩＋禮品","result":"西門慶藉翟謙搭上蔡京相府政治門路","keyPersonIds":["p1","p51","p36","p37","p9"]},
    {"id":"af7","name":"大興土木重修花園（翡翠軒・藏春塢）","kind":"銀兩交易","owlClass":"Transaction","chapter":19,"placeIds":["pl18","pl19","pl20"],"silver":"耗銀逾數千兩","result":"建成花園核心舞台，支撐中後段數十回敘事","keyPersonIds":["p1","p7","p9"]},
    {"id":"af8","name":"雪夜賞梅・吳月娘燒夜香感夫","kind":"宴飲","owlClass":"Banquet","chapter":21,"placeIds":["pl17"],"silver":"家宴金華酒果饌","result":"夫妻冰釋前嫌，確立吳月娘內宅正室地位","keyPersonIds":["p1","p2","p4","p6"]},
    {"id":"af9","name":"陷害來旺兒偷盜公案與宋惠蓮自縊","kind":"官司公案","owlClass":"Litigation","chapter":26,"placeIds":["pl17","pl1"],"silver":"假銀作證＋提刑縣衙打點","result":"來旺發配徐州，宋惠蓮含冤自縊，潘金蓮大勝","keyPersonIds":["p1","p6","p14","p15"]},
    {"id":"af10","name":"翡翠軒戲水與葡萄架避暑宴","kind":"宴飲","owlClass":"Banquet","chapter":27,"placeIds":["pl18","pl20"],"silver":"冰鎮瓜果酒饌","result":"李瓶兒懷孕得寵，潘金蓮借醉爭寵，矛盾激化","keyPersonIds":["p1","p6","p7","p8"]},
    {"id":"af11","name":"東京押送生辰綱・買授理刑副千戶","kind":"銀兩交易","owlClass":"Transaction","chapter":30,"placeIds":["pl2","pl26"],"silver":"壽禮蟒衣玉帶＋數百兩打點","result":"蔡京空名劄付授西門慶山東理刑副千戶","keyPersonIds":["p1","p36","p37","p51"]},
    {"id":"af12","name":"官哥滿月慶宴與開張獅子街緞子鋪","kind":"宴飲","owlClass":"Banquet","chapter":31,"placeIds":["pl17","pl28"],"silver":"開鋪資本數千兩・戲酒賀禮盈門","result":"生子加官雙喜臨門，西門府達全書鼎盛頂點","keyPersonIds":["p1","p7","p11","p47","p27"]},
    {"id":"af13","name":"包攬三萬引官鹽與臨清碼頭南貨採辦","kind":"銀兩交易","owlClass":"Transaction","chapter":48,"placeIds":["pl4","pl7","pl8"],"silver":"投入本銀二萬餘兩","result":"藉巡鹽御史蔡蘊提前支鹽，暴利翻倍","keyPersonIds":["p1","p43","p51","p47","p52"]},
    {"id":"af14","name":"苗青殺主千兩行賄枉法案","kind":"官司公案","owlClass":"Litigation","chapter":47,"placeIds":["pl1","pl7"],"silver":"受賄白銀一千兩","result":"西門慶與夏提刑枉法開脫兇手，引來御史彈劾","keyPersonIds":["p1","p39","p54","p42"]},
    {"id":"af15","name":"永福寺遇胡僧・獲贈房中秘藥","kind":"宴飲","owlClass":"Banquet","chapter":49,"placeIds":["pl34"],"silver":"齋僧設宴數十兩","result":"胡僧贈百粒春藥並戒勿多服，伏下死亡總因","keyPersonIds":["p1","p67"]},
    {"id":"af16","name":"雪獅子撲殺官哥與李瓶兒豪華大喪","kind":"宴飲","owlClass":"Banquet","chapter":62,"placeIds":["pl17","pl34"],"silver":"喪儀僧道祭席耗銀數千兩","result":"官哥夭折、瓶兒病逝，全書由盛轉衰大關目","keyPersonIds":["p1","p7","p6","p11","p2"]},
    {"id":"af17","name":"赴東京賀壽晉升理刑正千戶","kind":"銀兩交易","owlClass":"Transaction","chapter":70,"placeIds":["pl2","pl26"],"silver":"進京送禮盤纏逾千兩","result":"西門慶升任正千戶，結交朱勔何永壽，勢焰極盛","keyPersonIds":["p1","p36","p37","p40"]},
    {"id":"af18","name":"七十九回元宵連日宴樂與脫陽暴亡","kind":"宴飲","owlClass":"Banquet","chapter":79,"placeIds":["pl17","pl23"],"silver":"連日酒席與喪葬開支","result":"西門慶三十三歲暴亡，同日遺腹子孝哥誕生","keyPersonIds":["p1","p6","p2","p12"]},
    {"id":"af19","name":"張二官買補千戶缺・接盤西門舊業","kind":"銀兩交易","owlClass":"Transaction","chapter":80,"placeIds":["pl1"],"silver":"花銀買補官缺並納李嬌兒","result":"應伯爵轉投張二官，世態炎涼畢現","keyPersonIds":["p73","p27","p3"]},
    {"id":"af20","name":"武松歸清河殺嫂祭兄案","kind":"官司公案","owlClass":"Litigation","chapter":87,"placeIds":["pl22","pl1"],"silver":"詐稱一百兩銀買娶金蓮","result":"潘金蓮、王婆伏誅，武松上二龍山，血債得報","keyPersonIds":["p71","p6","p61"]},
    {"id":"af21","name":"陳經濟嚴州涉訟與臨清開大店","kind":"官司公案","owlClass":"Litigation","chapter":92,"placeIds":["pl15","pl4"],"silver":"敗盡家資・借貸開張","result":"陳經濟徹底淪落，終在守備府為張勝所殺","keyPersonIds":["p9","p4","p75","p8"]},
    {"id":"af22","name":"靖康戰亂・永福寺普淨超度與孝哥出家","kind":"宴飲","owlClass":"Banquet","chapter":100,"placeIds":["pl34","pl1"],"silver":"家產交與玳安（西門安）承襲","result":"普淨幻化點醒吳月娘，孝哥出家，百回歸於空幻","keyPersonIds":["p2","p12","p68","p13"]},
]


def load_js_object(path: Path, var_name: str):
    """用 node 或簡易解析？直接把 jpm-topics.js 透過 python 不需要 node，用 regex/json 或直接執行 python"""
    # 我們在這裡用 PowerShell/Node 都不必要，直接由 Python 讀 jpm-topics.js 並用簡單方式提取，或者直接用正則/ast？
    # 更穩妥：檢查有沒有 node；如果沒有，直接在 Python 端讀已寫好的 JSON 或解析。
    return None


def ttl_str(s: str) -> str:
    s = str(s).replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n")
    return f'"{s}"'


def main():
    meta_path = ROOT / "tools" / "_extracted_meta.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    cihua_chaps = meta["cihua_chapters"]
    cz_chaps = meta["cz_chapters"]

    cihua_full = (TEXTS_DIR / "金瓶梅詞話_萬曆本.txt").read_text(encoding="utf-8")

    # 統計每個核心人物在萬曆詞話本中的真實出現次數
    persons = []
    for sp in PERSONS_SPEC:
        cnt = 0
        for al in sp["alias"]:
            cnt += cihua_full.count(al)
        # 去重近似（例如 "西門慶" 含在全名中不重疊，但 "潘金蓮" 與 "金蓮" 重疊，改用正則互斥匹配）
        pat = "|".join(sorted((re.escape(a) for a in sp["alias"]), key=len, reverse=True))
        cnt = len(re.findall(pat, cihua_full))
        p = {
            "id": sp["id"],
            "name": sp["name"],
            "style": sp["style"],
            "household": sp["household"],
            "role": sp["role"],
            "owlClass": sp["owlClass"],
            "nativePlace": sp["nativePlace"],
            "mentionCount": cnt,
        }
        persons.append(p)

    # 組合 100 回雙版本回目
    chapters = []
    for i in range(1, 101):
        ct = cihua_chaps[i - 1]["title"] if i - 1 < len(cihua_chaps) else f"第{i}回"
        zt = cz_chaps[i - 1]["title"] if i - 1 < len(cz_chaps) else ct
        chapters.append({
            "id": i,
            "title": ct,
            "czTitle": zt,
        })

    editions = [
        {
            "id": "cihua",
            "name": "萬曆丁巳詞話本（新刻金瓶梅詞話）",
            "year": 1617,
            "dynasty": "明萬曆四十五年",
            "editor": "蘭陵笑笑生 原著",
            "chapters": 100,
            "description": "現存最早百回刊本系統，保留欣欣子序、廿公跋、入話詞曲與山東方言原貌",
            "derivedFrom": "manuscript",
            "isMain": True,
        },
        {
            "id": "wanli_ncl",
            "name": "明萬曆丁巳原刻本（臺灣國圖藏本 NCL-08629）",
            "year": 1617,
            "dynasty": "明萬曆四十五年丁巳",
            "editor": "蘭陵笑笑生 著 / 欣欣子 序 / 廿公 跋 / 東吳弄珠客 序",
            "chapters": 100,
            "description": "現存世界最權威萬曆詞話祖本，全帙34卷PDF已批量下載入庫，原生多模態VLM深度識讀原刊書影、序跋與開卷詩詞",
            "derivedFrom": "cihua",
            "isMain": True,
        },
        {
            "id": "chongzhen",
            "name": "明崇禎繡像本（新刻繡像批評金瓶梅）",
            "year": 1630,
            "dynasty": "明崇禎年間",
            "editor": "崇禎本改定者",
            "chapters": 100,
            "description": "重寫第一回「熱結十弟兄」、整齊百回對偶回目、精簡詞曲並附二百幅繡像與眉批",
            "derivedFrom": "cihua",
            "isMain": False,
        },
        {
            "id": "zhangzhupo",
            "name": "張竹坡評本（皋鶴堂批評第一奇書）",
            "year": 1695,
            "dynasty": "清康熙三十四年乙亥",
            "editor": "張竹坡 評點",
            "chapters": 100,
            "description": "早稻田大學藏康熙乙亥原刊20冊全卷PDF已完全下載入庫（614MB），全書100回回前總評已全部由原生多模態VLM視覺識別轉錄（共67,184字），並完整建立章回批評本體知識庫及4×7×N金學主題矩陣。",
            "derivedFrom": "chongzhen",
            "isMain": False,
        },
        {
            "id": "xujpm",
            "name": "續金瓶梅（清丁耀亢撰）",
            "year": 1660,
            "dynasty": "清順治十七年",
            "editor": "丁耀亢（紫陽道人）",
            "chapters": 64,
            "description": "清初最早續書，演靖康之變後西門家轉世果報，已入庫公版語料庫",
            "derivedFrom": "cihua",
            "isMain": False,
        },
    ]

    jpm_data = {
        "editions": editions,
        "chapters": chapters,
        "persons": persons,
        "places": PLACES_SPEC,
        "affairs": AFFAIRS_SPEC,
    }

    js_out = (
        "// 金瓶梅本體論 核心結構化數據（由 tools/build_ontology_and_data.py 自動生成）\n"
        "// 遵循 OWL 2 DL 本體規範：類、屬性、關係定義見 jpm-ontology.ttl\n\n"
        "const JPM_DATA = " + json.dumps(jpm_data, ensure_ascii=False, indent=2) + ";\n"
    )
    (DATA_DIR / "jpm-data.js").write_text(js_out, encoding="utf-8")

    # 讀取 corpus-manifest.js 中的 JSON（去掉前兩行註釋與 const JPM_CORPUS = ）
    manifest_json = json.loads((TEXTS_DIR / "manifest.json").read_text(encoding="utf-8"))

    # 也讀取 data/jpm-topics.js，提取其關係與專題實例（用簡單正則或直接解析，這裡用 node 不可保證存在，我們把 jpm-topics 結構化解析）
    topics_raw = (DATA_DIR / "jpm-topics.js").read_text(encoding="utf-8")

    def extract_array_objects(js_text: str, key: str):
        m = re.search(rf"\b{key}\s*:\s*\[(.*?)\n  \]", js_text, re.S)
        if not m:
            return []
        block = m.group(1)
        objs = []
        for line in block.splitlines():
            line = line.strip().rstrip(",")
            if not line.startswith("{") or not line.endswith("}"):
                continue
            # 轉為合法 JSON
            j = re.sub(r"([{,]\s*)([a-zA-Z_][a-zA-Z0-9_]*)\s*:", r'\1"\2":', line)
            j = j.replace("'", '"')
            try:
                objs.append(json.loads(j))
            except Exception:
                pass
        return objs

    households = extract_array_objects(topics_raw, "households")
    events = extract_array_objects(topics_raw, "events")
    schemes = extract_array_objects(topics_raw, "schemes")
    artifacts = extract_array_objects(topics_raw, "artifacts")
    poems = extract_array_objects(topics_raw, "poems")
    omens = extract_array_objects(topics_raw, "omens")
    comments = extract_array_objects(topics_raw, "commentsExtra")
    zzp_cmts = extract_array_objects(topics_raw, "zhangzhupoCommentaries")
    variants = extract_array_objects(topics_raw, "variantsExtra")
    relations = extract_array_objects(topics_raw, "relationsExtra")

    person_id_by_name = {p["name"]: p["id"] for p in persons}
    hh_id_by_name = {h["name"]: h["id"] for h in households}

    # ---------- 生成 OWL 2 DL 本體文件 jpm-ontology.ttl ----------
    ttl = []
    ttl.append("@prefix jpm:  <https://example.org/jpm#> .")
    ttl.append("@prefix owl:  <http://www.w3.org/2002/07/owl#> .")
    ttl.append("@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .")
    ttl.append("@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .")
    ttl.append("@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .")
    ttl.append("@prefix skos: <http://www.w3.org/2004/02/skos/core#> .")
    ttl.append("")
    ttl.append("################################################################")
    ttl.append("# 金瓶梅本體論 · The Plum in the Golden Vase Ontology (OWL 2 DL)")
    ttl.append("# 由 data/jpm-data.js + data/jpm-topics.js + data/corpus-manifest.js 生成")
    ttl.append(f"# 生成日期：{date.today()}")
    ttl.append("################################################################")
    ttl.append("")
    ttl.append("<https://example.org/jpm>")
    ttl.append("    a owl:Ontology ;")
    ttl.append('    rdfs:label "金瓶梅本體論"@zh ;')
    ttl.append('    rdfs:comment "以 OWL 2 DL 描述《金瓶梅》的人物圈層、宅第勢力、清河與運河空間、宴飲官司與銀兩交易、爭寵權謀、器物食貨、詞曲戲文、夢兆果報、版本譜系、異文與評點。"@zh .')
    ttl.append("")

    # 一、核心類（28 類）
    ttl.append("################################")
    ttl.append("# 一、核心類（owl:Class）")
    ttl.append("################################")
    classes = [
        ("Person", None, "人物"),
        ("Master", "Person", "宅主／大官人"),
        ("WifeConcubine", "Person", "妻妾"),
        ("MaidServant", "Person", "丫鬟僕從"),
        ("Official", "Person", "官宦權貴"),
        ("SwornBrother", "Person", "幫閒十弟兄"),
        ("Merchant", "Person", "商賈夥計"),
        ("Courtesan", "Person", "勾欄妓女／樂戶"),
        ("Matchmaker", "Person", "媒婆／三姑六婆"),
        ("Cleric", "Person", "僧道方士"),
        ("Household", None, "家族與社會圈層"),
        ("Place", None, "地理與空間"),
        ("Prefecture", "Place", "府州縣城"),
        ("Residence", "Place", "宅第園林"),
        ("Shop", "Place", "商鋪酒樓"),
        ("Brothel", "Place", "勾欄院落"),
        ("Temple", "Place", "寺觀庵院"),
        ("Event", None, "事件"),
        ("Banquet", "Event", "宴飲與喪儀"),
        ("Transaction", "Event", "銀兩貨殖與賄賂"),
        ("Litigation", "Event", "官司公案"),
        ("Scheme", None, "爭寵權謀"),
        ("Artifact", None, "器物食貨"),
        ("SongCi", None, "詞曲戲文"),
        ("Omen", None, "夢兆果報"),
        ("Edition", None, "版本"),
        ("Chapter", None, "回目"),
        ("VariantReading", None, "異文"),
        ("Commentary", None, "評點"),
        ("EditionGap", None, "古本版本缺口"),
        ("SilverEntry", None, "白銀帳目"),
        ("CulinaryItem", None, "飲食酒饌"),
        ("TuneTitle", None, "曲牌詞調"),
    ]
    for cname, parent, label in classes:
        if parent:
            ttl.append(f'jpm:{cname} a owl:Class ; rdfs:subClassOf jpm:{parent} ; rdfs:label "{label}"@zh .')
        else:
            ttl.append(f'jpm:{cname} a owl:Class ; rdfs:label "{label}"@zh .')
    ttl.append("")

    # 二、對象屬性（26 個）
    ttl.append("################################")
    ttl.append("# 二、對象屬性（owl:ObjectProperty）")
    ttl.append("################################")
    obj_props = [
        ("belongsToHousehold", "", "隸屬宅第／圈層"),
        ("husbandOf", "", "為夫"),
        ("wifeOf", "owl:inverseOf jpm:husbandOf ; ", "為妻妾"),
        ("servantOf", "", "服侍／僕從"),
        ("masterOf", "owl:inverseOf jpm:servantOf ; ", "為主"),
        ("parentOf", "", "父母"),
        ("childOf", "owl:inverseOf jpm:parentOf ; ", "子女"),
        ("siblingOf", "a owl:SymmetricProperty ; ", "兄弟姊妹"),
        ("swornBrotherOf", "a owl:SymmetricProperty ; ", "結義弟兄"),
        ("affairWith", "a owl:SymmetricProperty ; ", "私通／情愛"),
        ("patronOf", "", "靠山／提攜"),
        ("bribes", "", "行賄／請託"),
        ("businessPartnerOf", "a owl:SymmetricProperty ; ", "合夥經商"),
        ("rivalOf", "a owl:SymmetricProperty ; ", "爭寵／宿怨"),
        ("matchmakerFor", "", "作媒／牽線"),
        ("harms", "", "加害"),
        ("harmedBy", "owl:inverseOf jpm:harms ; ", "被害"),
        ("occursAt", "", "發生於空間"),
        ("inChapter", "", "見於回目"),
        ("involvesPerson", "", "涉及人物"),
        ("usesScheme", "", "施用權謀"),
        ("ownsArtifact", "", "持用器物"),
        ("foretells", "", "預兆"),
        ("derivedFrom", "a owl:TransitiveProperty ; ", "版本衍生自"),
        ("hasVariant", "", "存在異文"),
        ("commentsOn", "", "評點回目"),
        ("inEdition", "", "所屬版本"),
    ]
    for pname, extra, label in obj_props:
        ttl.append(f'jpm:{pname} a owl:ObjectProperty ; {extra}rdfs:label "{label}"@zh .')
    ttl.append("")

    # 三、數據屬性（24 個）
    ttl.append("################################")
    ttl.append("# 三、數據屬性（owl:DatatypeProperty）")
    ttl.append("################################")
    data_props = [
        ("styleName", "xsd:string", "稱謂／字號"),
        ("socialRole", "xsd:string", "身份職役"),
        ("nativePlace", "xsd:string", "籍貫"),
        ("mentionCount", "xsd:integer", "詞話本全文提及次數"),
        ("chapterNumber", "xsd:integer", "回次"),
        ("cihuaTitle", "xsd:string", "詞話本回目"),
        ("chongzhenTitle", "xsd:string", "崇禎本回目"),
        ("modernLocation", "xsd:string", "今地／空間位置"),
        ("longitude", "xsd:decimal", "經度"),
        ("latitude", "xsd:decimal", "緯度"),
        ("silverScale", "xsd:string", "銀兩規模"),
        ("eventOutcome", "xsd:string", "結果"),
        ("eventYear", "xsd:string", "紀年"),
        ("eventType", "xsd:string", "事件類型"),
        ("schemeType", "xsd:string", "權謀類型"),
        ("artifactType", "xsd:string", "器物類別"),
        ("poemContent", "xsd:string", "詞曲全文"),
        ("omenFulfilled", "xsd:string", "應驗結果"),
        ("commenterName", "xsd:string", "評點家"),
        ("commentText", "xsd:string", "評語正文"),
        ("cihuaReading", "xsd:string", "詞話本異文"),
        ("chongzhenReading", "xsd:string", "崇禎本異文"),
        ("editionYear", "xsd:integer", "刊刻年份"),
        ("gapAvailability", "xsd:string", "古本可得性"),
        ("vlmFile", "xsd:string", "VLM轉錄來源文件"),
        ("taelAmount", "xsd:decimal", "銀兩數額（兩）"),
        ("ledgerCategory", "xsd:string", "帳目分類"),
        ("sourceExcerpt", "xsd:string", "原文摘錄"),
        ("cihuaChars", "xsd:integer", "詞話本字數"),
        ("chongzhenChars", "xsd:integer", "崇禎本字數"),
        ("chongzhenCommentCount", "xsd:integer", "崇禎原刻批語數"),
        ("heatScore", "xsd:decimal", "回目冷熱指數"),
    ]
    for pname, rng, label in data_props:
        ttl.append(f'jpm:{pname} a owl:DatatypeProperty ; rdfs:range {rng} ; rdfs:label "{label}"@zh .')
    ttl.append("")

    # 四、實例：版本
    ttl.append("################################")
    ttl.append("# 四、實例：版本（Edition）")
    ttl.append("################################")
    for ed in editions:
        line = (
            f'jpm:ed_{ed["id"]} a jpm:Edition ; rdfs:label {ttl_str(ed["name"])}@zh ; '
            f'jpm:editionYear {ed["year"]} ; rdfs:comment {ttl_str(ed["description"])}@zh'
        )
        if ed["derivedFrom"] in {"cihua", "chongzhen"}:
            line += f' ; jpm:derivedFrom jpm:ed_{ed["derivedFrom"]}'
        ttl.append(line + " .")
    ttl.append("")

    # 五、實例：百回回目
    ttl.append("################################")
    ttl.append("# 五、實例：百回回目（Chapter）")
    ttl.append("################################")
    for ch in chapters:
        ch_label = f"第{ch['id']}回 " + ch["title"]
        ttl.append(
            f'jpm:ch{ch["id"]} a jpm:Chapter ; jpm:chapterNumber {ch["id"]} ; '
            f'rdfs:label {ttl_str(ch_label)}@zh ; '
            f'jpm:cihuaTitle {ttl_str(ch["title"])}@zh ; '
            f'jpm:chongzhenTitle {ttl_str(ch["czTitle"])}@zh .'
        )
    ttl.append("")

    # 六、實例：家族與社會圈層
    ttl.append("################################")
    ttl.append("# 六、實例：家族與社會圈層（Household）")
    ttl.append("################################")
    for h in households:
        hid = h["id"].replace("-", "_")
        ttl.append(
            f'jpm:{hid} a jpm:Household ; rdfs:label {ttl_str(h["name"])}@zh ; '
            f'rdfs:comment {ttl_str(h["desc"])}@zh .'
        )
    ttl.append("")

    # 七、實例：人物與人物關係
    ttl.append("################################")
    ttl.append("# 七、實例：人物（Person）")
    ttl.append("################################")
    for p in persons:
        hid = hh_id_by_name.get(p["household"], "").replace("-", "_")
        hh_part = f" ; jpm:belongsToHousehold jpm:{hid}" if hid else ""
        ttl.append(
            f'jpm:{p["id"]} a jpm:{p["owlClass"]} ; rdfs:label {ttl_str(p["name"])}@zh ; '
            f'jpm:styleName {ttl_str(p["style"])}@zh ; jpm:socialRole {ttl_str(p["role"])}@zh ; '
            f'jpm:nativePlace {ttl_str(p["nativePlace"])}@zh ; jpm:mentionCount {p["mentionCount"]}{hh_part} .'
        )
    ttl.append("")

    ttl.append("################################")
    ttl.append("# 八、人物關係三元組")
    ttl.append("################################")
    rel_count = 0
    for r in relations:
        s = person_id_by_name.get(r.get("subjectName"))
        o = person_id_by_name.get(r.get("objectName"))
        if s and o:
            ttl.append(f'jpm:{s} jpm:{r["predicate"]} jpm:{o} .')
            rel_count += 1
    ttl.append("")

    # 九、地理與空間
    ttl.append("################################")
    ttl.append("# 九、地理與空間（Place）")
    ttl.append("################################")
    for pl in PLACES_SPEC:
        coord_part = ""
        if len(pl["coord"]) == 2:
            coord_part = f' ; jpm:longitude {pl["coord"][0]} ; jpm:latitude {pl["coord"][1]}'
        ttl.append(
            f'jpm:{pl["id"]} a jpm:{pl["owlClass"]} ; rdfs:label {ttl_str(pl["name"])}@zh ; '
            f'jpm:modernLocation {ttl_str(pl["modernLocation"])}@zh{coord_part} .'
        )
    ttl.append("")

    # 十、宴飲・銀兩交易・官司公案
    ttl.append("################################")
    ttl.append("# 十、世情大事（Banquet / Transaction / Litigation）")
    ttl.append("################################")
    for af in AFFAIRS_SPEC:
        pl_parts = "".join(f" ; jpm:occursAt jpm:{pid}" for pid in af["placeIds"])
        kp_parts = "".join(f" ; jpm:involvesPerson jpm:{pid}" for pid in af["keyPersonIds"])
        ttl.append(
            f'jpm:{af["id"]} a jpm:{af["owlClass"]} ; rdfs:label {ttl_str(af["name"])}@zh ; '
            f'jpm:inChapter jpm:ch{af["chapter"]} ; jpm:silverScale {ttl_str(af["silver"])}@zh ; '
            f'jpm:eventOutcome {ttl_str(af["result"])}@zh{pl_parts}{kp_parts} .'
        )
    ttl.append("")

    # 十一、事件譜、權謀、器物、詞曲、夢兆、評點、異文、古本缺口
    ttl.append("################################")
    ttl.append("# 十一、專題實例（Event / Scheme / Artifact / SongCi / Omen / Commentary / Variant / Gap）")
    ttl.append("################################")
    for e in events:
        ch = e.get("chapter", 1)
        ttl.append(
            f'jpm:{e["id"]} a jpm:Event ; rdfs:label {ttl_str(e["name"])}@zh ; '
            f'jpm:eventYear {ttl_str(e.get("year",""))}@zh ; jpm:eventType {ttl_str(e.get("type",""))}@zh ; '
            f'jpm:inChapter jpm:ch{ch} ; rdfs:comment {ttl_str(e.get("desc",""))}@zh .'
        )
    for sc in schemes:
        ch = sc.get("chapter", 1)
        ttl.append(
            f'jpm:{sc["id"]} a jpm:Scheme ; rdfs:label {ttl_str(sc["name"])}@zh ; '
            f'jpm:schemeType {ttl_str(sc.get("type",""))}@zh ; jpm:inChapter jpm:ch{ch} ; '
            f'rdfs:comment {ttl_str(sc.get("desc",""))}@zh ; jpm:eventOutcome {ttl_str(sc.get("outcome",""))}@zh .'
        )
    for a in artifacts:
        ch = a.get("chapter", 1)
        ttl.append(
            f'jpm:{a["id"]} a jpm:Artifact ; rdfs:label {ttl_str(a["name"])}@zh ; '
            f'jpm:artifactType {ttl_str(a.get("type",""))}@zh ; jpm:inChapter jpm:ch{ch} ; '
            f'rdfs:comment {ttl_str(a.get("desc",""))}@zh .'
        )
    for idx, pm in enumerate(poems, 1):
        ch = pm.get("chapter", 1)
        ttl.append(
            f'jpm:poem{idx} a jpm:SongCi ; rdfs:label {ttl_str(pm["title"])}@zh ; '
            f'jpm:inChapter jpm:ch{ch} ; jpm:poemContent {ttl_str(pm.get("content",""))}@zh .'
        )
    for idx, om in enumerate(omens, 1):
        ch = om.get("chapter", 1)
        ttl.append(
            f'jpm:omen{idx} a jpm:Omen ; rdfs:label {ttl_str(om["content"][:40])}@zh ; '
            f'jpm:inChapter jpm:ch{ch} ; jpm:omenFulfilled {ttl_str(om.get("fulfilled",""))}@zh .'
        )
    for idx, cm in enumerate(comments, 1):
        ch = cm.get("chapter", 1)
        ttl.append(
            f'jpm:cmt{idx} a jpm:Commentary ; jpm:commenterName {ttl_str(cm["commenter"])}@zh ; '
            f'jpm:commentsOn jpm:ch{ch} ; jpm:commentText {ttl_str(cm["text"])}@zh .'
        )
    for idx, zc in enumerate(zzp_cmts, 1):
        ch = zc.get("chapter", 1)
        t_label = zc.get("title", f"張竹坡第{ch}回總評")
        quote = zc.get("quote", "")
        thesis = zc.get("keyThesis", "")
        vlm_file = zc.get("vlmFile", "")
        vlm_triple = f'jpm:vlmFile {ttl_str(vlm_file)} ; ' if vlm_file else ""
        ttl.append(
            f'jpm:zzp_cmt{idx} a jpm:Commentary ; rdfs:label {ttl_str(t_label)}@zh ; '
            f'jpm:commenterName "張竹坡"@zh ; jpm:commentsOn jpm:ch{ch} ; '
            f'jpm:inEdition jpm:ed_zhangzhupo ; {vlm_triple}'
            f'jpm:commentText {ttl_str(quote)}@zh ; rdfs:comment {ttl_str(thesis)}@zh .'
        )
    for idx, vr in enumerate(variants, 1):
        ch = vr.get("chapter", 1)
        ttl.append(
            f'jpm:var{idx} a jpm:VariantReading ; rdfs:label {ttl_str(vr["item"])}@zh ; '
            f'jpm:inChapter jpm:ch{ch} ; jpm:cihuaReading {ttl_str(vr["cihua"])}@zh ; '
            f'jpm:chongzhenReading {ttl_str(vr["chongzhen"])}@zh .'
        )
    for idx, g in enumerate(manifest_json.get("gaps", []), 1):
        ttl.append(
            f'jpm:gap{idx} a jpm:EditionGap ; rdfs:label {ttl_str(g["edition"])}@zh ; '
            f'jpm:gapAvailability {ttl_str(g["tier"])}@zh ; rdfs:comment {ttl_str(g["detail"])}@zh .'
        )

    # 十二、深度挖掘實例（白銀帳目、飲食酒饌、曲牌詞調、百回定量指標）
    deep_path = ROOT / "tools" / "_deep_data.json"
    if deep_path.exists():
        deep = json.loads(deep_path.read_text(encoding="utf-8"))
        ttl.append("")
        ttl.append("################################")
        ttl.append("# 十二、深度挖掘實例（SilverEntry / CulinaryItem / TuneTitle / Chapter Metrics）")
        ttl.append("################################")
        for cp in deep.get("chapterProfiles", []):
            ttl.append(
                f'jpm:ch{cp["chapter"]} jpm:cihuaChars {cp["cihuaChars"]} ; '
                f'jpm:chongzhenChars {cp["czChars"]} ; '
                f'jpm:chongzhenCommentCount {cp["czComments"]} ; '
                f'jpm:heatScore {cp["heatScore"]} .'
            )
        for idx, se in enumerate(deep.get("silverSamples", []), 1):
            ttl.append(
                f'jpm:silver{idx} a jpm:SilverEntry ; rdfs:label {ttl_str(se["raw"])}@zh ; '
                f'jpm:taelAmount {se["taels"]} ; jpm:ledgerCategory {ttl_str(se["category"])}@zh ; '
                f'jpm:inChapter jpm:ch{se["chapter"]} ; jpm:sourceExcerpt {ttl_str(se["excerpt"])}@zh .'
            )
        for idx, cu in enumerate(deep.get("culinary", []), 1):
            ttl.append(
                f'jpm:food{idx} a jpm:CulinaryItem ; rdfs:label {ttl_str(cu["name"])}@zh ; '
                f'jpm:artifactType {ttl_str(cu["category"])}@zh ; jpm:mentionCount {cu["count"]} .'
            )
        for idx, tu in enumerate(deep.get("tunes", []), 1):
            ttl.append(
                f'jpm:tune{idx} a jpm:TuneTitle ; rdfs:label {ttl_str(tu["name"])}@zh ; '
                f'jpm:artifactType {ttl_str(tu["category"])}@zh ; jpm:mentionCount {tu["count"]} .'
            )

    ttl_text = "\n".join(ttl) + "\n"
    (ROOT / "jpm-ontology.ttl").write_text(ttl_text, encoding="utf-8")

    # 統計三元組數（按每條陳述中的 ; 與 . 估算精確三元組數）
    triples = 0
    for line in ttl:
        s = line.strip()
        if not s or s.startswith("#") or s.startswith("@prefix"):
            continue
        if s.endswith("."):
            triples += s.count(";") + 1
    print(f"Generated data/jpm-data.js: {len(persons)} persons, {len(chapters)} chapters, {len(PLACES_SPEC)} places, {len(AFFAIRS_SPEC)} affairs")
    print(f"Generated jpm-ontology.ttl: {len(classes)} classes, {len(obj_props)} objProps, {len(data_props)} dataProps, {rel_count} person-relations, ~{triples} triples")
    top5 = sorted(persons, key=lambda x: x["mentionCount"], reverse=True)[:8]
    print("Top mentioned persons (Cihua full text):", [(p["name"], p["mentionCount"]) for p in top5])


if __name__ == "__main__":
    main()
