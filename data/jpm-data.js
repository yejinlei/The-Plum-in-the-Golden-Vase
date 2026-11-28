// 金瓶梅本體論 核心結構化數據（由 tools/build_ontology_and_data.py 自動生成）
// 遵循 OWL 2 DL 本體規範：類、屬性、關係定義見 jpm-ontology.ttl

const JPM_DATA = {
  "editions": [
    {
      "id": "cihua",
      "name": "萬曆丁巳詞話本（新刻金瓶梅詞話）",
      "year": 1617,
      "dynasty": "明萬曆四十五年",
      "editor": "蘭陵笑笑生 原著",
      "chapters": 100,
      "description": "現存最早百回刊本系統，保留欣欣子序、廿公跋、入話詞曲與山東方言原貌",
      "derivedFrom": "manuscript",
      "isMain": true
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
      "isMain": true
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
      "isMain": false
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
      "isMain": false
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
      "isMain": false
    }
  ],
  "chapters": [
    {
      "id": 1,
      "title": "景陽岡武松打虎　潘金蓮嫌夫賣風月",
      "czTitle": "西門慶熱結十弟兄　武二郎冷遇親哥嫂"
    },
    {
      "id": 2,
      "title": "西門慶簾下遇金蓮　王婆子貪賄說風情",
      "czTitle": "俏潘娘簾下勾情　老王婆茶坊說技"
    },
    {
      "id": 3,
      "title": "王婆定十件挨光計　西門慶茶房戲金蓮",
      "czTitle": "定挨光王婆受賄　設圈套浪子私挑"
    },
    {
      "id": 4,
      "title": "淫婦背武大偷奸　鄆哥不憤鬧茶肆",
      "czTitle": "赴巫山潘氏幽歡　鬧茶坊鄆哥義憤"
    },
    {
      "id": 5,
      "title": "鄆哥幫捉罵王婆　淫婦藥酖武大郎",
      "czTitle": "捉姦情鄆哥定計　飲鴆藥武大遭殃"
    },
    {
      "id": 6,
      "title": "西門慶買囑何九　王婆打酒遇大雨",
      "czTitle": "何九受賄瞞天　王婆幫閑遇雨"
    },
    {
      "id": 7,
      "title": "薛婆兒說娶孟玉樓　楊姑娘氣罵張四舅",
      "czTitle": "薛媒婆說娶孟三兒　楊姑娘氣罵張四舅"
    },
    {
      "id": 8,
      "title": "潘金蓮永夜盼西門慶　燒夫靈和尚聽淫聲",
      "czTitle": "盼情郎佳人占鬼卦　燒夫靈和尚聽淫聲"
    },
    {
      "id": 9,
      "title": "西門慶計娶潘金蓮　武都頭誤打李外傳",
      "czTitle": "西門慶偷娶潘金蓮　武都頭誤打李皂隸"
    },
    {
      "id": 10,
      "title": "武二充配孟州道　妻妾宴賞芙蓉亭",
      "czTitle": "義士充配孟州道　妻妾玩賞芙蓉亭"
    },
    {
      "id": 11,
      "title": "潘金蓮激打孫雪娥　西門慶梳籠李桂姐",
      "czTitle": "潘金蓮激打孫雪娥　西門慶梳籠李桂姐"
    },
    {
      "id": 12,
      "title": "潘金蓮私僕受辱　劉理星魘勝貪財",
      "czTitle": "潘金蓮私僕受辱　劉理星魘勝求財"
    },
    {
      "id": 13,
      "title": "李瓶兒隔牆密約　迎春女窺隙偷光",
      "czTitle": "李瓶姐牆頭密約　迎春兒隙底私窺"
    },
    {
      "id": 14,
      "title": "花子虛因氣喪身　李瓶兒送奸赴會",
      "czTitle": "花子虛因氣喪身　李瓶兒迎姦赴會"
    },
    {
      "id": 15,
      "title": "佳人笑賞翫燈樓　狎客幫嫖麗春院",
      "czTitle": "佳人笑賞玩燈樓　狎客幫嫖麗春院"
    },
    {
      "id": 16,
      "title": "西門慶謀財娶婦　應伯爵慶喜追歡",
      "czTitle": "西門慶擇吉佳期　應伯爵追歡喜慶"
    },
    {
      "id": 17,
      "title": "宇給事劾倒楊提督　李瓶兒招贅蔣竹山",
      "czTitle": "宇給事劾倒楊提督　李瓶兒許嫁蔣竹山"
    },
    {
      "id": 18,
      "title": "來保上東京幹事　陳經濟花園管工",
      "czTitle": "賂相府西門脫禍　見嬌娘敬濟銷魂"
    },
    {
      "id": 19,
      "title": "草裏蛇邏打蔣竹山　李瓶兒情感西門慶",
      "czTitle": "草里蛇邏打蔣竹山　李瓶兒情感西門慶"
    },
    {
      "id": 20,
      "title": "孟玉樓義勸吳月娘　西門慶大鬧麗春院",
      "czTitle": "傻幫閑趨奉鬧華筵　痴子弟爭鋒毀花院"
    },
    {
      "id": 21,
      "title": "吳月娘掃雪烹茶　應伯爵替花勾使",
      "czTitle": "吳月娘掃雪烹茶　應伯爵替花邀酒"
    },
    {
      "id": 22,
      "title": "西門慶私淫來旺婦　春梅正色罵李銘",
      "czTitle": "蕙蓮兒偷期蒙愛　春梅姐正色閑邪"
    },
    {
      "id": 23,
      "title": "玉簫觀風賽月房　金蓮竊聽藏春塢",
      "czTitle": "賭棋枰瓶兒輸鈔　覷藏春潘氏潛蹤"
    },
    {
      "id": 24,
      "title": "陳經濟元夜戲嬌姿　惠祥怒詈來旺婦",
      "czTitle": "敬濟元夜戲嬌姿　惠祥怒詈來旺婦"
    },
    {
      "id": 25,
      "title": "雪娥透露蝶蜂情　來旺醉謗西門慶",
      "czTitle": "吳月娘春晝鞦韆　來旺兒醉中謗訕"
    },
    {
      "id": 26,
      "title": "來旺兒遞解徐州　宋惠連含羞自縊",
      "czTitle": "來旺兒遞解徐州　宋蕙蓮含羞自縊"
    },
    {
      "id": 27,
      "title": "李瓶兒私語翡翠軒　潘金蓮醉鬧葡萄架",
      "czTitle": "李瓶兒私語翡翠軒　潘金蓮醉鬧葡萄架"
    },
    {
      "id": 28,
      "title": "陳經濟因鞋戲金蓮　西門慶怒打鐵棍兒",
      "czTitle": "陳敬濟徼幸得金蓮　西門慶糊塗打鐵棍"
    },
    {
      "id": 29,
      "title": "吳神仙貴賤相人　潘金蓮蘭湯午戰",
      "czTitle": "吳神仙冰鑒定終身　潘金蓮蘭湯邀午戰"
    },
    {
      "id": 30,
      "title": "來保押送生辰擔　西門慶生子喜加官",
      "czTitle": "蔡太師擅恩錫爵　西門慶生子加官"
    },
    {
      "id": 31,
      "title": "琴童藏壺覷玉簫　西門慶開宴吃喜酒",
      "czTitle": "琴童兒藏壺構釁　西門慶開宴為歡"
    },
    {
      "id": 32,
      "title": "李桂姐拜娘認女　應伯爵打渾趨時",
      "czTitle": "李桂姐趨炎認女　潘金蓮懷妒驚兒"
    },
    {
      "id": 33,
      "title": "陳經濟失鑰罰唱　韓道國縱婦爭鋒",
      "czTitle": "陳敬濟失鑰罰唱　韓道國縱婦爭鋒"
    },
    {
      "id": 34,
      "title": "書僮兒因寵攬事　平安兒含恨戳舌",
      "czTitle": "獻芳樽內室乞恩　受私賄後庭說事"
    },
    {
      "id": 35,
      "title": "西門慶挾恨責平安　書僮兒妝旦勸狎客",
      "czTitle": "西門慶為男寵報仇　書童兒作女妝媚客"
    },
    {
      "id": 36,
      "title": "翟謙寄書尋女子　西門慶結交蔡狀元",
      "czTitle": "翟管家寄書尋女子　蔡狀元留飲借盤纏"
    },
    {
      "id": 37,
      "title": "馮媽媽說嫁韓氏女　西門慶包占王六兒",
      "czTitle": "馮媽媽說嫁韓愛姐　西門慶包占王六兒"
    },
    {
      "id": 38,
      "title": "西門慶夾打二搗鬼　潘金蓮雪夜弄琵琶",
      "czTitle": "王六兒棒槌打搗鬼　潘金蓮雪夜弄琵琶"
    },
    {
      "id": 39,
      "title": "西門慶玉皇廟打醮　吳月娘聽尼僧說經",
      "czTitle": "寄法名官哥穿道服　散生日敬濟拜冤家"
    },
    {
      "id": 40,
      "title": "抱孩童瓶兒希寵　妝丫鬟金蓮市愛",
      "czTitle": "抱孩童瓶兒希寵　妝丫鬟金蓮市愛"
    },
    {
      "id": 41,
      "title": "西門慶與喬大戶結親　潘金蓮共李瓶兒鬭氣",
      "czTitle": "兩孩兒聯姻共笑嬉　二佳人憤深同氣苦"
    },
    {
      "id": 42,
      "title": "豪家攔門翫煙火　貴客高樓醉賞燈",
      "czTitle": "逞豪華門前放煙火　賞元宵樓上醉花燈"
    },
    {
      "id": 43,
      "title": "為失金西門慶罵金蓮　因結親月娘會喬太太",
      "czTitle": "爭寵愛金蓮惹氣　賣富貴吳月攀親"
    },
    {
      "id": 44,
      "title": "吳月娘留宿李桂姐　西門慶醉拶夏花兒",
      "czTitle": "避馬房侍女偷金　下象棋佳人消夜"
    },
    {
      "id": 45,
      "title": "桂姐央留夏花兒　月娘含怒罵玳安",
      "czTitle": "應伯爵勸當銅鑼　李瓶兒解衣銀姐"
    },
    {
      "id": 46,
      "title": "元夜遊行遇雪雨　妻妾笑卜龜兒卦",
      "czTitle": "元夜游行遇雪雨　妻妾戲笑卜龜兒"
    },
    {
      "id": 47,
      "title": "王六兒說事圖財　西門慶受贓枉法",
      "czTitle": "苗青貪財害主　西門枉法受贓"
    },
    {
      "id": 48,
      "title": "曾御史參劾提刑官　蔡太師奏行七件事",
      "czTitle": "弄私情戲贈一枝桃　走捷徑探歸七件事"
    },
    {
      "id": 49,
      "title": "西門慶迎請宋巡按　永福寺餞行遇胡僧",
      "czTitle": "請巡按屈體求榮　遇胡僧現身施藥"
    },
    {
      "id": 50,
      "title": "琴童潛聽燕鶯歡　玳安嬉游蝴蝶巷",
      "czTitle": "琴童潛聽燕鶯歡　玳安嬉游蝴蝶巷"
    },
    {
      "id": 51,
      "title": "月娘聽演金剛科　桂姐躲在西門宅",
      "czTitle": "打貓兒金蓮品玉　鬥葉子敬濟輸金"
    },
    {
      "id": 52,
      "title": "應伯爵山洞戲春嬌　潘金蓮花園看蘑菇",
      "czTitle": "應伯爵山洞戲春嬌　潘金蓮花園調愛婿"
    },
    {
      "id": 53,
      "title": "吳月娘承歡求子息　李瓶兒酬願保兒童",
      "czTitle": "潘金蓮驚散幽歡　吳月娘拜求子息"
    },
    {
      "id": 54,
      "title": "應伯爵郊園會諸友　任醫官豪家看病症",
      "czTitle": "應伯爵隔花戲金釧　任醫官垂帳診瓶兒"
    },
    {
      "id": 55,
      "title": "西門慶東京慶壽旦　苗員外揚州送歌童",
      "czTitle": "西門慶兩番慶壽旦　苗員外一諾送歌童"
    },
    {
      "id": 56,
      "title": "西門慶周濟常時節　應伯爵舉薦水秀才",
      "czTitle": "西門慶捐金助朋友　常峙節得鈔傲妻兒"
    },
    {
      "id": 57,
      "title": "道長老募修永福寺　薛姑子勸捨陀羅經",
      "czTitle": "開緣簿千金喜舍　戲雕欄一笑回嗔"
    },
    {
      "id": 58,
      "title": "懷妒忌金蓮打秋菊　乞臘肉磨鏡叟訴冤",
      "czTitle": "潘金蓮打狗傷人　孟玉樓周貧磨鏡"
    },
    {
      "id": 59,
      "title": "西門慶摔死雪獅子　李瓶兒痛哭官哥兒",
      "czTitle": "西門慶露陽驚愛月　李瓶兒睹物哭官哥"
    },
    {
      "id": 60,
      "title": "李瓶兒因暗氣惹病　西門慶立緞鋪開張",
      "czTitle": "李瓶兒病纏死孽　西門慶官作生涯"
    },
    {
      "id": 61,
      "title": "韓道國筵請西門慶　李瓶兒苦痛宴重陽",
      "czTitle": "西門慶乘醉燒陰戶　李瓶兒帶病宴重陽"
    },
    {
      "id": 62,
      "title": "潘道士解禳祭燈壇　西門慶大哭李瓶兒",
      "czTitle": "潘道士法遣黃巾士　西門慶大哭李瓶兒"
    },
    {
      "id": 63,
      "title": "親朋祭奠開筵宴　西門慶觀戲感李瓶",
      "czTitle": "韓畫士傳真作遺愛　西門慶觀戲動深悲"
    },
    {
      "id": 64,
      "title": "玉簫跪央潘金蓮　合衛官祭富室娘",
      "czTitle": "玉簫跪受三章約　書童私掛一帆風"
    },
    {
      "id": 65,
      "title": "吳道官迎殯頒眞容　宋御史結豪請六黃",
      "czTitle": "願同穴一時喪禮盛　守孤靈半夜口脂香"
    },
    {
      "id": 66,
      "title": "翟管家寄書致賻　黃眞人煉度薦亡",
      "czTitle": "翟管家寄書致賻　黃真人發牒薦亡"
    },
    {
      "id": 67,
      "title": "西門慶書房賞雪　李瓶兒夢訴幽情",
      "czTitle": "西門慶書房賞雪　李瓶兒夢訴幽情"
    },
    {
      "id": 68,
      "title": "鄭月兒賣俏透密意　玳安慇勤尋文嫂",
      "czTitle": "應伯爵戲銜玉臂　玳安兒密訪蜂媒"
    },
    {
      "id": 69,
      "title": "文嫂通情林太太　王三官中詐求奸",
      "czTitle": "招宣府初調林太太　麗春院驚走王三官"
    },
    {
      "id": 70,
      "title": "西門慶工完陞級　羣僚庭參朱太尉",
      "czTitle": "老太監引酌朝房　二提刑庭參太尉"
    },
    {
      "id": 71,
      "title": "李瓶兒何千戶家托夢　提刑官引奏朝儀",
      "czTitle": "李瓶兒何家托夢　提刑官引奏朝儀"
    },
    {
      "id": 72,
      "title": "王三官拜西門為義父　應伯爵替李銘釋冤",
      "czTitle": "潘金蓮摳打如意兒　王三官義拜西門慶"
    },
    {
      "id": 73,
      "title": "潘金蓮不憤憶吹簫　郁大姐夜唱鬧五更",
      "czTitle": "潘金蓮不憤憶吹簫　西門慶新試白綾帶"
    },
    {
      "id": 74,
      "title": "宋御史索求八仙鼎　吳月娘聽宣黃氏卷",
      "czTitle": "潘金蓮香腮偎玉　薛姑子佛口談經"
    },
    {
      "id": 75,
      "title": "春梅毀罵申二姐　玉簫愬言潘金蓮",
      "czTitle": "因抱恙玉姐含酸　為護短金蓮潑醋"
    },
    {
      "id": 76,
      "title": "孟玉樓解慍吳月娘　西門慶斥逐溫葵軒",
      "czTitle": "春梅嬌撒西門慶　畫童哭躲溫葵軒"
    },
    {
      "id": 77,
      "title": "西門慶踏雪訪愛月　賁四嫂倚牖盼佳期",
      "czTitle": "西門慶踏雪訪愛月　賁四嫂帶水戰情郎"
    },
    {
      "id": 78,
      "title": "西門慶兩戰林太太　吳月娘翫燈請藍氏",
      "czTitle": "林太太鴛幃再戰　如意兒莖露獨嘗"
    },
    {
      "id": 79,
      "title": "西門慶貪慾得病　吳月娘墓生產子",
      "czTitle": "西門慶貪欲喪命　吳月娘失偶生兒"
    },
    {
      "id": 80,
      "title": "陳經濟竊玉偷香　李嬌兒盜財歸院",
      "czTitle": "潘金蓮售色赴東床　李嬌兒盜財歸麗院"
    },
    {
      "id": 81,
      "title": "韓道國拐財倚勢　湯來保欺主背恩",
      "czTitle": "韓道國拐財遠遁　湯來保欺主背恩"
    },
    {
      "id": 82,
      "title": "潘金蓮月夜偷期　陳經濟畫樓雙羙",
      "czTitle": "陳敬濟弄一得雙　潘金蓮熱心冷面"
    },
    {
      "id": 83,
      "title": "秋菊含恨洩幽情　春梅寄柬諧佳會",
      "czTitle": "秋菊含恨泄幽情　春梅寄柬諧佳會"
    },
    {
      "id": 84,
      "title": "吳月娘大鬧碧霞宮　宋公明義釋清風寨",
      "czTitle": "吳月娘大鬧碧霞宮　曾靜師化緣雪澗洞"
    },
    {
      "id": 85,
      "title": "月娘識破金蓮姦情　薛嫂月夜賣春梅",
      "czTitle": "吳月娘識破姦情　春梅姐不垂別淚"
    },
    {
      "id": 86,
      "title": "雪娥唆打陳經濟　王婆售利嫁金蓮",
      "czTitle": "雪娥唆打陳敬濟　金蓮解渴王潮兒"
    },
    {
      "id": 87,
      "title": "王婆子貪財受報　武都頭殺嫂祭兄",
      "czTitle": "王婆子貪財忘禍　武都頭殺嫂祭兄"
    },
    {
      "id": 88,
      "title": "潘金蓮托夢守禦府　吳月娘佈施募緣僧",
      "czTitle": "陳敬濟感舊祭金蓮　龐大姐埋屍托張勝"
    },
    {
      "id": 89,
      "title": "清明節寡婦上新墳　吳月娘誤入永福寺",
      "czTitle": "清明節寡婦上新墳　永福寺夫人逢故主"
    },
    {
      "id": 90,
      "title": "來旺盜拐孫雪娥　雪娥官賣守備府",
      "czTitle": "來旺偷拐孫雪娥　雪娥受辱守備府"
    },
    {
      "id": 91,
      "title": "孟玉樓愛嫁李衙內　李衙內怒打玉簪兒",
      "czTitle": "孟玉樓愛嫁李衙內　李衙內怒打玉簪兒"
    },
    {
      "id": 92,
      "title": "陳經濟被陷嚴州府　吳月娘大鬧授官廳",
      "czTitle": "陳敬濟被陷嚴州府　吳月娘大鬧授官廳"
    },
    {
      "id": 93,
      "title": "王杏庵仗義賙貧　任道士因財惹禍",
      "czTitle": "王杏庵義恤貧兒　金道士孌淫少弟"
    },
    {
      "id": 94,
      "title": "劉二醉毆陳經濟　洒家店雪娥為娼",
      "czTitle": "大酒樓劉二撒潑　灑家店雪娥為娼"
    },
    {
      "id": 95,
      "title": "平安偷盜假當物　薛嫂喬計說人情",
      "czTitle": "玳安兒竊玉成婚　吳典恩負心被辱"
    },
    {
      "id": 96,
      "title": "春梅遊玩舊家池館　守備使張勝尋經濟",
      "czTitle": "春梅姐游舊家池館　楊光彥作當面豺狼"
    },
    {
      "id": 97,
      "title": "經濟守禦府用事　薛嫂賣花說姻親",
      "czTitle": "假弟妹暗續鸞膠　真夫婦明諧花燭"
    },
    {
      "id": 98,
      "title": "陳經濟臨清開大店　韓愛姐翠館遇情郎",
      "czTitle": "陳敬濟臨清逢舊識　韓愛姐翠館遇情郎"
    },
    {
      "id": 99,
      "title": "劉二醉罵王六兒　張勝忿殺陳經濟",
      "czTitle": "劉二醉罵王六兒　張勝竊聽陳敬濟"
    },
    {
      "id": 100,
      "title": "韓愛姐湖州尋父　普靜師薦拔羣冤",
      "czTitle": "韓愛姐路遇二搗鬼　普靜師幻度孝哥兒"
    }
  ],
  "persons": [
    {
      "id": "p1",
      "name": "西門慶",
      "style": "四泉",
      "household": "西門府內宅",
      "role": "宅主／理刑千戶",
      "owlClass": "Master",
      "nativePlace": "山東清河縣",
      "mentionCount": 5137
    },
    {
      "id": "p2",
      "name": "吳月娘",
      "style": "正室大娘",
      "household": "西門府內宅",
      "role": "正妻",
      "owlClass": "WifeConcubine",
      "nativePlace": "清河左衛吳千戶家",
      "mentionCount": 1964
    },
    {
      "id": "p3",
      "name": "李嬌兒",
      "style": "二娘",
      "household": "西門府內宅",
      "role": "二房妾室（出身麗春院）",
      "owlClass": "WifeConcubine",
      "nativePlace": "清河縣麗春院",
      "mentionCount": 286
    },
    {
      "id": "p4",
      "name": "孟玉樓",
      "style": "三娘",
      "household": "西門府內宅",
      "role": "三房妾室（原楊家寡婦）",
      "owlClass": "WifeConcubine",
      "nativePlace": "清河縣南街",
      "mentionCount": 638
    },
    {
      "id": "p5",
      "name": "孫雪娥",
      "style": "四娘",
      "household": "西門府內宅",
      "role": "四房妾室（掌廚房）",
      "owlClass": "WifeConcubine",
      "nativePlace": "清河縣",
      "mentionCount": 258
    },
    {
      "id": "p6",
      "name": "潘金蓮",
      "style": "五娘",
      "household": "西門府內宅",
      "role": "五房妾室（原武大妻）",
      "owlClass": "WifeConcubine",
      "nativePlace": "清河縣南門外",
      "mentionCount": 1409
    },
    {
      "id": "p7",
      "name": "李瓶兒",
      "style": "六娘",
      "household": "西門府內宅",
      "role": "六房妾室（原花子虛妻）",
      "owlClass": "WifeConcubine",
      "nativePlace": "東京開封（原梁中書妾）",
      "mentionCount": 964
    },
    {
      "id": "p8",
      "name": "龐春梅",
      "style": "周守備夫人",
      "household": "西門府內宅",
      "role": "潘金蓮房大丫鬟→守備夫人",
      "owlClass": "MaidServant",
      "nativePlace": "清河縣",
      "mentionCount": 834
    },
    {
      "id": "p9",
      "name": "陳經濟",
      "style": "姑爺",
      "household": "西門府內宅",
      "role": "西門大姐夫婿（東京陳洪之子）",
      "owlClass": "Master",
      "nativePlace": "東京開封",
      "mentionCount": 960
    },
    {
      "id": "p10",
      "name": "西門大姐",
      "style": "長女",
      "household": "西門府內宅",
      "role": "西門慶原配陳氏所生女",
      "owlClass": "WifeConcubine",
      "nativePlace": "清河縣",
      "mentionCount": 495
    },
    {
      "id": "p11",
      "name": "官哥",
      "style": "長子",
      "household": "西門府內宅",
      "role": "西門慶與李瓶兒之子（早夭）",
      "owlClass": "Master",
      "nativePlace": "清河縣",
      "mentionCount": 107
    },
    {
      "id": "p12",
      "name": "孝哥",
      "style": "遺腹子",
      "household": "西門府內宅",
      "role": "吳月娘所生子→永福寺出家",
      "owlClass": "Master",
      "nativePlace": "清河縣",
      "mentionCount": 53
    },
    {
      "id": "p13",
      "name": "玳安",
      "style": "小廝頭",
      "household": "府中僕從與家人",
      "role": "西門慶貼身小廝→繼承家業",
      "owlClass": "MaidServant",
      "nativePlace": "清河縣",
      "mentionCount": 857
    },
    {
      "id": "p14",
      "name": "來旺",
      "style": "家人",
      "household": "府中僕從與家人",
      "role": "西門府家人（宋惠蓮夫）",
      "owlClass": "MaidServant",
      "nativePlace": "清河縣",
      "mentionCount": 174
    },
    {
      "id": "p15",
      "name": "宋惠蓮",
      "style": "來旺妻",
      "household": "府中僕從與家人",
      "role": "廚娘（與西門慶私通後自縊）",
      "owlClass": "MaidServant",
      "nativePlace": "清河縣",
      "mentionCount": 101
    },
    {
      "id": "p16",
      "name": "平安",
      "style": "小廝",
      "household": "府中僕從與家人",
      "role": "看門小廝",
      "owlClass": "MaidServant",
      "nativePlace": "清河縣",
      "mentionCount": 250
    },
    {
      "id": "p17",
      "name": "琴童",
      "style": "小廝",
      "household": "府中僕從與家人",
      "role": "西門府小廝",
      "owlClass": "MaidServant",
      "nativePlace": "清河縣",
      "mentionCount": 255
    },
    {
      "id": "p18",
      "name": "畫童",
      "style": "小廝",
      "household": "府中僕從與家人",
      "role": "書房小廝",
      "owlClass": "MaidServant",
      "nativePlace": "清河縣",
      "mentionCount": 115
    },
    {
      "id": "p19",
      "name": "書童",
      "style": "小廝",
      "household": "府中僕從與家人",
      "role": "書房小廝（原蘇州人）",
      "owlClass": "MaidServant",
      "nativePlace": "蘇州",
      "mentionCount": 0
    },
    {
      "id": "p20",
      "name": "秋菊",
      "style": "丫鬟",
      "household": "府中僕從與家人",
      "role": "潘金蓮房粗使丫鬟",
      "owlClass": "MaidServant",
      "nativePlace": "清河縣",
      "mentionCount": 153
    },
    {
      "id": "p21",
      "name": "小玉",
      "style": "丫鬟",
      "household": "府中僕從與家人",
      "role": "吳月娘貼身丫鬟（後嫁玳安）",
      "owlClass": "MaidServant",
      "nativePlace": "清河縣",
      "mentionCount": 255
    },
    {
      "id": "p22",
      "name": "迎春",
      "style": "丫鬟",
      "household": "府中僕從與家人",
      "role": "李瓶兒房大丫鬟",
      "owlClass": "MaidServant",
      "nativePlace": "清河縣",
      "mentionCount": 250
    },
    {
      "id": "p23",
      "name": "繡春",
      "style": "丫鬟",
      "household": "府中僕從與家人",
      "role": "李瓶兒房丫鬟",
      "owlClass": "MaidServant",
      "nativePlace": "清河縣",
      "mentionCount": 0
    },
    {
      "id": "p24",
      "name": "蘭香",
      "style": "丫鬟",
      "household": "府中僕從與家人",
      "role": "孟玉樓房丫鬟",
      "owlClass": "MaidServant",
      "nativePlace": "清河縣",
      "mentionCount": 62
    },
    {
      "id": "p25",
      "name": "如意兒",
      "style": "奶娘",
      "household": "府中僕從與家人",
      "role": "官哥奶娘（瓶兒死後得寵）",
      "owlClass": "MaidServant",
      "nativePlace": "清河縣",
      "mentionCount": 135
    },
    {
      "id": "p26",
      "name": "來興",
      "style": "家人",
      "household": "府中僕從與家人",
      "role": "買辦家人",
      "owlClass": "MaidServant",
      "nativePlace": "清河縣",
      "mentionCount": 99
    },
    {
      "id": "p27",
      "name": "應伯爵",
      "style": "光侯",
      "household": "十弟兄幫閒圈",
      "role": "幫閒頭領・綢緞鋪破落戶",
      "owlClass": "SwornBrother",
      "nativePlace": "清河縣",
      "mentionCount": 1033
    },
    {
      "id": "p28",
      "name": "謝希大",
      "style": "子純",
      "household": "十弟兄幫閒圈",
      "role": "幫閒弟兄（清河衛千戶後裔）",
      "owlClass": "SwornBrother",
      "nativePlace": "清河縣",
      "mentionCount": 172
    },
    {
      "id": "p29",
      "name": "花子虛",
      "style": "花二哥",
      "household": "十弟兄幫閒圈",
      "role": "花太監姪兒・李瓶兒前夫",
      "owlClass": "SwornBrother",
      "nativePlace": "清河縣",
      "mentionCount": 73
    },
    {
      "id": "p30",
      "name": "祝實念",
      "style": "祝麻子",
      "household": "十弟兄幫閒圈",
      "role": "十弟兄之一",
      "owlClass": "SwornBrother",
      "nativePlace": "清河縣",
      "mentionCount": 0
    },
    {
      "id": "p31",
      "name": "孫天化",
      "style": "孫寡嘴",
      "household": "十弟兄幫閒圈",
      "role": "十弟兄之一",
      "owlClass": "SwornBrother",
      "nativePlace": "清河縣",
      "mentionCount": 9
    },
    {
      "id": "p32",
      "name": "吳典恩",
      "style": "吳二哥",
      "household": "十弟兄幫閒圈",
      "role": "陰陽生→驛丞",
      "owlClass": "SwornBrother",
      "nativePlace": "清河縣",
      "mentionCount": 43
    },
    {
      "id": "p33",
      "name": "常峙節",
      "style": "常二哥",
      "household": "十弟兄幫閒圈",
      "role": "十弟兄之一（居貧守分）",
      "owlClass": "SwornBrother",
      "nativePlace": "清河縣",
      "mentionCount": 0
    },
    {
      "id": "p34",
      "name": "白賚光",
      "style": "白皇親",
      "household": "十弟兄幫閒圈",
      "role": "十弟兄之一",
      "owlClass": "SwornBrother",
      "nativePlace": "清河縣",
      "mentionCount": 0
    },
    {
      "id": "p35",
      "name": "卜志道",
      "style": "卜兄弟",
      "household": "十弟兄幫閒圈",
      "role": "十弟兄之一（早卒）",
      "owlClass": "SwornBrother",
      "nativePlace": "清河縣",
      "mentionCount": 3
    },
    {
      "id": "p36",
      "name": "蔡京",
      "style": "元長",
      "household": "蔡京相府與官場",
      "role": "當朝太師（西門慶義父）",
      "owlClass": "Official",
      "nativePlace": "東京開封",
      "mentionCount": 61
    },
    {
      "id": "p37",
      "name": "翟謙",
      "style": "雲峰",
      "household": "蔡京相府與官場",
      "role": "蔡京相府管家（關鍵中間人）",
      "owlClass": "Official",
      "nativePlace": "東京開封",
      "mentionCount": 72
    },
    {
      "id": "p38",
      "name": "周秀",
      "style": "南軒",
      "household": "蔡京相府與官場",
      "role": "濟南兵馬守備→統制（娶春梅）",
      "owlClass": "Official",
      "nativePlace": "山東清河",
      "mentionCount": 61
    },
    {
      "id": "p39",
      "name": "夏延齡",
      "style": "龍溪",
      "household": "蔡京相府與官場",
      "role": "山東提刑所正千戶（西門慶同僚）",
      "owlClass": "Official",
      "nativePlace": "山東",
      "mentionCount": 125
    },
    {
      "id": "p40",
      "name": "何永壽",
      "style": "藍溪",
      "household": "蔡京相府與官場",
      "role": "山東提刑所副千戶",
      "owlClass": "Official",
      "nativePlace": "東京",
      "mentionCount": 101
    },
    {
      "id": "p41",
      "name": "荊忠",
      "style": "南崗",
      "household": "蔡京相府與官場",
      "role": "山東兵馬都監",
      "owlClass": "Official",
      "nativePlace": "山東",
      "mentionCount": 45
    },
    {
      "id": "p42",
      "name": "宋喬年",
      "style": "松原",
      "household": "蔡京相府與官場",
      "role": "山東巡按御史",
      "owlClass": "Official",
      "nativePlace": "東京",
      "mentionCount": 69
    },
    {
      "id": "p43",
      "name": "蔡蘊",
      "style": "一泉",
      "household": "蔡京相府與官場",
      "role": "兩淮巡鹽御史（新科狀元）",
      "owlClass": "Official",
      "nativePlace": "東京",
      "mentionCount": 28
    },
    {
      "id": "p44",
      "name": "安忱",
      "style": "鳳山",
      "household": "蔡京相府與官場",
      "role": "工部主事",
      "owlClass": "Official",
      "nativePlace": "東京",
      "mentionCount": 23
    },
    {
      "id": "p45",
      "name": "林太太",
      "style": "王招宣妻",
      "household": "蔡京相府與官場",
      "role": "王招宣府遺孀（與西門慶私通）",
      "owlClass": "Official",
      "nativePlace": "清河縣",
      "mentionCount": 12
    },
    {
      "id": "p46",
      "name": "陳文昭",
      "style": "東平府尹",
      "household": "蔡京相府與官場",
      "role": "東平府清官知府",
      "owlClass": "Official",
      "nativePlace": "東平府",
      "mentionCount": 5
    },
    {
      "id": "p47",
      "name": "韓道國",
      "style": "韓二",
      "household": "西門商鋪與夥計",
      "role": "緞子鋪大夥計（王六兒夫）",
      "owlClass": "Merchant",
      "nativePlace": "清河縣",
      "mentionCount": 269
    },
    {
      "id": "p48",
      "name": "王六兒",
      "style": "韓嫂子",
      "household": "西門商鋪與夥計",
      "role": "韓道國妻（西門慶外室）",
      "owlClass": "Merchant",
      "nativePlace": "清河縣獅子街",
      "mentionCount": 135
    },
    {
      "id": "p49",
      "name": "傅自新",
      "style": "傅之新",
      "household": "西門商鋪與夥計",
      "role": "生藥鋪總管夥計",
      "owlClass": "Merchant",
      "nativePlace": "清河縣",
      "mentionCount": 93
    },
    {
      "id": "p50",
      "name": "賁四",
      "style": "賁地傳",
      "household": "西門商鋪與夥計",
      "role": "絨線鋪掌櫃・匠作",
      "owlClass": "Merchant",
      "nativePlace": "清河縣",
      "mentionCount": 200
    },
    {
      "id": "p51",
      "name": "來保",
      "style": "大管家",
      "household": "西門商鋪與夥計",
      "role": "西門府核心管家兼採辦",
      "owlClass": "Merchant",
      "nativePlace": "清河縣",
      "mentionCount": 196
    },
    {
      "id": "p52",
      "name": "崔本",
      "style": "崔大哥",
      "household": "西門商鋪與夥計",
      "role": "湖州採辦夥計",
      "owlClass": "Merchant",
      "nativePlace": "清河縣",
      "mentionCount": 34
    },
    {
      "id": "p53",
      "name": "喬大戶",
      "style": "喬皇親",
      "household": "西門商鋪與夥計",
      "role": "清河富商（與西門府結親）",
      "owlClass": "Merchant",
      "nativePlace": "清河縣",
      "mentionCount": 141
    },
    {
      "id": "p54",
      "name": "苗青",
      "style": "揚州惡僕",
      "household": "西門商鋪與夥計",
      "role": "謀財殺主行賄西門慶者",
      "owlClass": "Merchant",
      "nativePlace": "揚州",
      "mentionCount": 59
    },
    {
      "id": "p55",
      "name": "韓愛姐",
      "style": "韓道國女",
      "household": "西門商鋪與夥計",
      "role": "入蔡府為妾→臨清愛慕陳經濟",
      "owlClass": "Courtesan",
      "nativePlace": "清河縣",
      "mentionCount": 97
    },
    {
      "id": "p56",
      "name": "李桂姐",
      "style": "三媽女",
      "household": "勾欄院落與樂戶",
      "role": "麗春院名妓（李嬌兒姪女）",
      "owlClass": "Courtesan",
      "nativePlace": "清河縣麗春院",
      "mentionCount": 385
    },
    {
      "id": "p57",
      "name": "吳銀兒",
      "style": "吳家院",
      "household": "勾欄院落與樂戶",
      "role": "吳家院名妓（認李瓶兒為乾娘）",
      "owlClass": "Courtesan",
      "nativePlace": "清河縣",
      "mentionCount": 165
    },
    {
      "id": "p58",
      "name": "鄭愛月",
      "style": "鄭家院",
      "household": "勾欄院落與樂戶",
      "role": "鄭家院名妓（機敏善交際）",
      "owlClass": "Courtesan",
      "nativePlace": "清河縣",
      "mentionCount": 105
    },
    {
      "id": "p59",
      "name": "鄭愛香",
      "style": "鄭家院",
      "household": "勾欄院落與樂戶",
      "role": "鄭愛月姊",
      "owlClass": "Courtesan",
      "nativePlace": "清河縣",
      "mentionCount": 43
    },
    {
      "id": "p60",
      "name": "李銘",
      "style": "樂工",
      "household": "勾欄院落與樂戶",
      "role": "麗春院樂工・小優",
      "owlClass": "Courtesan",
      "nativePlace": "清河縣",
      "mentionCount": 154
    },
    {
      "id": "p61",
      "name": "王婆",
      "style": "王乾娘",
      "household": "僧道尼庵與三姑六婆",
      "role": "紫石街茶坊媒婆",
      "owlClass": "Matchmaker",
      "nativePlace": "清河縣紫石街",
      "mentionCount": 298
    },
    {
      "id": "p62",
      "name": "薛嫂",
      "style": "薛媒婆",
      "household": "僧道尼庵與三姑六婆",
      "role": "牙婆・官媒（說合孟玉樓等）",
      "owlClass": "Matchmaker",
      "nativePlace": "清河縣",
      "mentionCount": 239
    },
    {
      "id": "p63",
      "name": "文嫂",
      "style": "文媒婆",
      "household": "僧道尼庵與三姑六婆",
      "role": "串門媒婆（牽線林太太）",
      "owlClass": "Matchmaker",
      "nativePlace": "清河縣",
      "mentionCount": 99
    },
    {
      "id": "p64",
      "name": "薛姑子",
      "style": "尼姑",
      "household": "僧道尼庵與三姑六婆",
      "role": "觀音庵尼姑・宣卷講經",
      "owlClass": "Cleric",
      "nativePlace": "清河縣",
      "mentionCount": 81
    },
    {
      "id": "p65",
      "name": "王姑子",
      "style": "尼姑",
      "household": "僧道尼庵與三姑六婆",
      "role": "尼姑（與薛姑子爭寵內宅）",
      "owlClass": "Cleric",
      "nativePlace": "清河縣",
      "mentionCount": 81
    },
    {
      "id": "p66",
      "name": "吳道官",
      "style": "道錄司",
      "household": "僧道尼庵與三姑六婆",
      "role": "玉皇廟道士（西門慶結義場主）",
      "owlClass": "Cleric",
      "nativePlace": "清河縣",
      "mentionCount": 53
    },
    {
      "id": "p67",
      "name": "胡僧",
      "style": "梵僧",
      "household": "僧道尼庵與三姑六婆",
      "role": "永福寺異域僧人（贈房中藥）",
      "owlClass": "Cleric",
      "nativePlace": "西域",
      "mentionCount": 42
    },
    {
      "id": "p68",
      "name": "普淨禪師",
      "style": "高僧",
      "household": "僧道尼庵與三姑六婆",
      "role": "永福寺禪師（百回超度幻化孝哥）",
      "owlClass": "Cleric",
      "nativePlace": "五臺山→永福寺",
      "mentionCount": 0
    },
    {
      "id": "p69",
      "name": "吳神仙",
      "style": "相士",
      "household": "僧道尼庵與三姑六婆",
      "role": "雲遊相士（二十九回總預言）",
      "owlClass": "Cleric",
      "nativePlace": "江湖",
      "mentionCount": 15
    },
    {
      "id": "p70",
      "name": "武大",
      "style": "武植",
      "household": "清河親戚與鄰里",
      "role": "炊餅小販（潘金蓮前夫）",
      "owlClass": "Merchant",
      "nativePlace": "陽穀縣→清河縣",
      "mentionCount": 218
    },
    {
      "id": "p71",
      "name": "武松",
      "style": "行者",
      "household": "清河親戚與鄰里",
      "role": "清河都頭→二龍山好漢（手刃金蓮）",
      "owlClass": "Official",
      "nativePlace": "清河縣",
      "mentionCount": 367
    },
    {
      "id": "p72",
      "name": "吳鎧",
      "style": "大舅",
      "household": "清河親戚與鄰里",
      "role": "吳月娘長兄・清河左衛指揮",
      "owlClass": "Official",
      "nativePlace": "清河縣",
      "mentionCount": 224
    },
    {
      "id": "p73",
      "name": "張二官",
      "style": "張官人",
      "household": "清河親戚與鄰里",
      "role": "清河富豪（西門慶死後頂補官缺納嬌兒）",
      "owlClass": "Master",
      "nativePlace": "清河縣",
      "mentionCount": 25
    },
    {
      "id": "p74",
      "name": "蔣竹山",
      "style": "太醫",
      "household": "清河親戚與鄰里",
      "role": "清河醫生（曾贅婿李瓶兒）",
      "owlClass": "Merchant",
      "nativePlace": "清河縣",
      "mentionCount": 58
    },
    {
      "id": "p75",
      "name": "李衙內",
      "style": "通判子",
      "household": "清河親戚與鄰里",
      "role": "嚴州知縣之子（娶孟玉樓）",
      "owlClass": "Official",
      "nativePlace": "嚴州",
      "mentionCount": 19
    }
  ],
  "places": [
    {
      "id": "pl1",
      "name": "清河縣",
      "level": "縣城（核心舞台）",
      "owlClass": "Prefecture",
      "modernLocation": "河北清河／山東臨清一帶",
      "coord": [
        115.67,
        37.07
      ]
    },
    {
      "id": "pl2",
      "name": "東京開封",
      "level": "都城",
      "owlClass": "Prefecture",
      "modernLocation": "河南開封",
      "coord": [
        114.31,
        34.8
      ]
    },
    {
      "id": "pl3",
      "name": "東平府",
      "level": "府治",
      "owlClass": "Prefecture",
      "modernLocation": "山東東平",
      "coord": [
        116.47,
        35.93
      ]
    },
    {
      "id": "pl4",
      "name": "臨清碼頭",
      "level": "運河鈔關",
      "owlClass": "Prefecture",
      "modernLocation": "山東臨清",
      "coord": [
        115.71,
        36.84
      ]
    },
    {
      "id": "pl5",
      "name": "陽穀縣",
      "level": "縣城",
      "owlClass": "Prefecture",
      "modernLocation": "山東陽穀",
      "coord": [
        115.79,
        36.11
      ]
    },
    {
      "id": "pl6",
      "name": "景陽岡",
      "level": "山崗",
      "owlClass": "Prefecture",
      "modernLocation": "山東陽穀張秋鎮",
      "coord": [
        115.96,
        36.1
      ]
    },
    {
      "id": "pl7",
      "name": "揚州",
      "level": "鹽業重鎮",
      "owlClass": "Prefecture",
      "modernLocation": "江蘇揚州",
      "coord": [
        119.41,
        32.39
      ]
    },
    {
      "id": "pl8",
      "name": "湖州",
      "level": "絲綢產地",
      "owlClass": "Prefecture",
      "modernLocation": "浙江湖州",
      "coord": [
        120.09,
        30.89
      ]
    },
    {
      "id": "pl9",
      "name": "蘇州",
      "level": "江南都會",
      "owlClass": "Prefecture",
      "modernLocation": "江蘇蘇州",
      "coord": [
        120.58,
        31.3
      ]
    },
    {
      "id": "pl10",
      "name": "杭州",
      "level": "江南都會",
      "owlClass": "Prefecture",
      "modernLocation": "浙江杭州",
      "coord": [
        120.15,
        30.28
      ]
    },
    {
      "id": "pl11",
      "name": "泰安州（岱嶽）",
      "level": "進香聖地",
      "owlClass": "Prefecture",
      "modernLocation": "山東泰安泰山",
      "coord": [
        117.09,
        36.2
      ]
    },
    {
      "id": "pl12",
      "name": "徐州",
      "level": "配所／重鎮",
      "owlClass": "Prefecture",
      "modernLocation": "江蘇徐州",
      "coord": [
        117.28,
        34.2
      ]
    },
    {
      "id": "pl13",
      "name": "孟州",
      "level": "配所",
      "owlClass": "Prefecture",
      "modernLocation": "河南孟州",
      "coord": [
        112.79,
        34.91
      ]
    },
    {
      "id": "pl14",
      "name": "濟南府",
      "level": "省城",
      "owlClass": "Prefecture",
      "modernLocation": "山東濟南",
      "coord": [
        117.12,
        36.65
      ]
    },
    {
      "id": "pl15",
      "name": "嚴州府",
      "level": "府治",
      "owlClass": "Prefecture",
      "modernLocation": "浙江建德梅城",
      "coord": [
        119.5,
        29.54
      ]
    },
    {
      "id": "pl16",
      "name": "滄州",
      "level": "州治",
      "owlClass": "Prefecture",
      "modernLocation": "河北滄州",
      "coord": [
        116.84,
        38.3
      ]
    },
    {
      "id": "pl17",
      "name": "西門府正廳與後院",
      "level": "宅第核心",
      "owlClass": "Residence",
      "modernLocation": "清河縣大街（小說空間）",
      "coord": [
        115.68,
        37.08
      ]
    },
    {
      "id": "pl18",
      "name": "翡翠軒",
      "level": "園林樓閣",
      "owlClass": "Residence",
      "modernLocation": "西門府花園內",
      "coord": [
        115.69,
        37.09
      ]
    },
    {
      "id": "pl19",
      "name": "藏春塢",
      "level": "園林秘室",
      "owlClass": "Residence",
      "modernLocation": "西門府花園雪洞",
      "coord": [
        115.69,
        37.07
      ]
    },
    {
      "id": "pl20",
      "name": "葡萄架",
      "level": "園林景點",
      "owlClass": "Residence",
      "modernLocation": "西門府花園",
      "coord": [
        115.7,
        37.08
      ]
    },
    {
      "id": "pl21",
      "name": "卷棚與荷花池",
      "level": "宴飲園林",
      "owlClass": "Residence",
      "modernLocation": "西門府花園",
      "coord": [
        115.68,
        37.06
      ]
    },
    {
      "id": "pl22",
      "name": "紫石街武大宅",
      "level": "民居",
      "owlClass": "Residence",
      "modernLocation": "清河縣紫石街",
      "coord": [
        115.65,
        37.06
      ]
    },
    {
      "id": "pl23",
      "name": "獅子街花家宅與燈市",
      "level": "宅第街市",
      "owlClass": "Residence",
      "modernLocation": "清河縣獅子街",
      "coord": [
        115.66,
        37.09
      ]
    },
    {
      "id": "pl24",
      "name": "周守備府",
      "level": "官邸",
      "owlClass": "Residence",
      "modernLocation": "清河縣守備署",
      "coord": [
        115.72,
        37.1
      ]
    },
    {
      "id": "pl25",
      "name": "王招宣府",
      "level": "勳貴宅第",
      "owlClass": "Residence",
      "modernLocation": "清河縣",
      "coord": [
        115.64,
        37.08
      ]
    },
    {
      "id": "pl26",
      "name": "蔡京太師府",
      "level": "相府",
      "owlClass": "Residence",
      "modernLocation": "東京開封",
      "coord": [
        114.32,
        34.81
      ]
    },
    {
      "id": "pl27",
      "name": "西門生藥鋪",
      "level": "商鋪",
      "owlClass": "Shop",
      "modernLocation": "清河縣大街西門府門面",
      "coord": [
        115.67,
        37.08
      ]
    },
    {
      "id": "pl28",
      "name": "獅子街緞子鋪",
      "level": "商鋪",
      "owlClass": "Shop",
      "modernLocation": "清河縣獅子街",
      "coord": [
        115.66,
        37.08
      ]
    },
    {
      "id": "pl29",
      "name": "解當鋪與絨線鋪",
      "level": "商鋪",
      "owlClass": "Shop",
      "modernLocation": "清河縣大街",
      "coord": [
        115.68,
        37.07
      ]
    },
    {
      "id": "pl30",
      "name": "王婆茶坊",
      "level": "茶肆",
      "owlClass": "Shop",
      "modernLocation": "清河縣紫石街",
      "coord": [
        115.65,
        37.06
      ]
    },
    {
      "id": "pl31",
      "name": "獅子樓",
      "level": "酒樓",
      "owlClass": "Shop",
      "modernLocation": "清河縣獅子街",
      "coord": [
        115.66,
        37.1
      ]
    },
    {
      "id": "pl32",
      "name": "麗春院",
      "level": "勾欄院落",
      "owlClass": "Brothel",
      "modernLocation": "清河縣勾欄巷",
      "coord": [
        115.64,
        37.05
      ]
    },
    {
      "id": "pl33",
      "name": "鄭家院・吳家院",
      "level": "勾欄院落",
      "owlClass": "Brothel",
      "modernLocation": "清河縣勾欄巷",
      "coord": [
        115.63,
        37.05
      ]
    },
    {
      "id": "pl34",
      "name": "永福寺",
      "level": "佛寺（結局舞台）",
      "owlClass": "Temple",
      "modernLocation": "清河縣城外",
      "coord": [
        115.74,
        37.05
      ]
    },
    {
      "id": "pl35",
      "name": "玉皇廟",
      "level": "道觀（結義之所）",
      "owlClass": "Temple",
      "modernLocation": "清河縣城外",
      "coord": [
        115.62,
        37.1
      ]
    },
    {
      "id": "pl36",
      "name": "觀音庵與泰山碧霞宮",
      "level": "尼庵道觀",
      "owlClass": "Temple",
      "modernLocation": "清河縣／泰山",
      "coord": [
        117.1,
        36.25
      ]
    }
  ],
  "affairs": [
    {
      "id": "af1",
      "name": "玉皇廟熱結十弟兄",
      "kind": "宴飲",
      "owlClass": "Banquet",
      "chapter": 1,
      "placeIds": [
        "pl35"
      ],
      "silver": "十人份子銀數兩",
      "result": "西門慶建立清河幫閒社交核心",
      "keyPersonIds": [
        "p1",
        "p27",
        "p28",
        "p29"
      ]
    },
    {
      "id": "af2",
      "name": "王婆茶坊十件挨光與鴆殺武大案",
      "kind": "官司公案",
      "owlClass": "Litigation",
      "chapter": 5,
      "placeIds": [
        "pl22",
        "pl30"
      ],
      "silver": "賄賂何九叔銀十兩、縣衙打點銀數十兩",
      "result": "武大被害，武松告狀被駁，埋下八十七回血債",
      "keyPersonIds": [
        "p1",
        "p6",
        "p61",
        "p70",
        "p71"
      ]
    },
    {
      "id": "af3",
      "name": "武松獅子樓誤殺李外傳案",
      "kind": "官司公案",
      "owlClass": "Litigation",
      "chapter": 10,
      "placeIds": [
        "pl31",
        "pl3"
      ],
      "silver": "西門慶疏通官府上下打點",
      "result": "武松刺配孟州，西門慶暫脫大禍",
      "keyPersonIds": [
        "p71",
        "p1",
        "p46"
      ]
    },
    {
      "id": "af4",
      "name": "花子虛分家涉訟與李瓶兒過牆運財",
      "kind": "銀兩交易",
      "owlClass": "Transaction",
      "chapter": 14,
      "placeIds": [
        "pl23",
        "pl17"
      ],
      "silver": "暗渡白銀三千兩、珠寶器玩無算",
      "result": "花子虛氣死，資財成為西門慶擴建花園資本",
      "keyPersonIds": [
        "p1",
        "p7",
        "p29"
      ]
    },
    {
      "id": "af5",
      "name": "元宵獅子街燈市宴飲",
      "kind": "宴飲",
      "owlClass": "Banquet",
      "chapter": 15,
      "placeIds": [
        "pl23"
      ],
      "silver": "席面燈火果酒數十兩",
      "result": "西門妻妾與李瓶兒共賞燈市，世俗繁華之極致",
      "keyPersonIds": [
        "p1",
        "p2",
        "p4",
        "p6",
        "p7"
      ]
    },
    {
      "id": "af6",
      "name": "東京行賄蔡京消弭楊戩案波及",
      "kind": "銀兩交易",
      "owlClass": "Transaction",
      "chapter": 17,
      "placeIds": [
        "pl2",
        "pl26"
      ],
      "silver": "白銀五百兩＋禮品",
      "result": "西門慶藉翟謙搭上蔡京相府政治門路",
      "keyPersonIds": [
        "p1",
        "p51",
        "p36",
        "p37",
        "p9"
      ]
    },
    {
      "id": "af7",
      "name": "大興土木重修花園（翡翠軒・藏春塢）",
      "kind": "銀兩交易",
      "owlClass": "Transaction",
      "chapter": 19,
      "placeIds": [
        "pl18",
        "pl19",
        "pl20"
      ],
      "silver": "耗銀逾數千兩",
      "result": "建成花園核心舞台，支撐中後段數十回敘事",
      "keyPersonIds": [
        "p1",
        "p7",
        "p9"
      ]
    },
    {
      "id": "af8",
      "name": "雪夜賞梅・吳月娘燒夜香感夫",
      "kind": "宴飲",
      "owlClass": "Banquet",
      "chapter": 21,
      "placeIds": [
        "pl17"
      ],
      "silver": "家宴金華酒果饌",
      "result": "夫妻冰釋前嫌，確立吳月娘內宅正室地位",
      "keyPersonIds": [
        "p1",
        "p2",
        "p4",
        "p6"
      ]
    },
    {
      "id": "af9",
      "name": "陷害來旺兒偷盜公案與宋惠蓮自縊",
      "kind": "官司公案",
      "owlClass": "Litigation",
      "chapter": 26,
      "placeIds": [
        "pl17",
        "pl1"
      ],
      "silver": "假銀作證＋提刑縣衙打點",
      "result": "來旺發配徐州，宋惠蓮含冤自縊，潘金蓮大勝",
      "keyPersonIds": [
        "p1",
        "p6",
        "p14",
        "p15"
      ]
    },
    {
      "id": "af10",
      "name": "翡翠軒戲水與葡萄架避暑宴",
      "kind": "宴飲",
      "owlClass": "Banquet",
      "chapter": 27,
      "placeIds": [
        "pl18",
        "pl20"
      ],
      "silver": "冰鎮瓜果酒饌",
      "result": "李瓶兒懷孕得寵，潘金蓮借醉爭寵，矛盾激化",
      "keyPersonIds": [
        "p1",
        "p6",
        "p7",
        "p8"
      ]
    },
    {
      "id": "af11",
      "name": "東京押送生辰綱・買授理刑副千戶",
      "kind": "銀兩交易",
      "owlClass": "Transaction",
      "chapter": 30,
      "placeIds": [
        "pl2",
        "pl26"
      ],
      "silver": "壽禮蟒衣玉帶＋數百兩打點",
      "result": "蔡京空名劄付授西門慶山東理刑副千戶",
      "keyPersonIds": [
        "p1",
        "p36",
        "p37",
        "p51"
      ]
    },
    {
      "id": "af12",
      "name": "官哥滿月慶宴與開張獅子街緞子鋪",
      "kind": "宴飲",
      "owlClass": "Banquet",
      "chapter": 31,
      "placeIds": [
        "pl17",
        "pl28"
      ],
      "silver": "開鋪資本數千兩・戲酒賀禮盈門",
      "result": "生子加官雙喜臨門，西門府達全書鼎盛頂點",
      "keyPersonIds": [
        "p1",
        "p7",
        "p11",
        "p47",
        "p27"
      ]
    },
    {
      "id": "af13",
      "name": "包攬三萬引官鹽與臨清碼頭南貨採辦",
      "kind": "銀兩交易",
      "owlClass": "Transaction",
      "chapter": 48,
      "placeIds": [
        "pl4",
        "pl7",
        "pl8"
      ],
      "silver": "投入本銀二萬餘兩",
      "result": "藉巡鹽御史蔡蘊提前支鹽，暴利翻倍",
      "keyPersonIds": [
        "p1",
        "p43",
        "p51",
        "p47",
        "p52"
      ]
    },
    {
      "id": "af14",
      "name": "苗青殺主千兩行賄枉法案",
      "kind": "官司公案",
      "owlClass": "Litigation",
      "chapter": 47,
      "placeIds": [
        "pl1",
        "pl7"
      ],
      "silver": "受賄白銀一千兩",
      "result": "西門慶與夏提刑枉法開脫兇手，引來御史彈劾",
      "keyPersonIds": [
        "p1",
        "p39",
        "p54",
        "p42"
      ]
    },
    {
      "id": "af15",
      "name": "永福寺遇胡僧・獲贈房中秘藥",
      "kind": "宴飲",
      "owlClass": "Banquet",
      "chapter": 49,
      "placeIds": [
        "pl34"
      ],
      "silver": "齋僧設宴數十兩",
      "result": "胡僧贈百粒春藥並戒勿多服，伏下死亡總因",
      "keyPersonIds": [
        "p1",
        "p67"
      ]
    },
    {
      "id": "af16",
      "name": "雪獅子撲殺官哥與李瓶兒豪華大喪",
      "kind": "宴飲",
      "owlClass": "Banquet",
      "chapter": 62,
      "placeIds": [
        "pl17",
        "pl34"
      ],
      "silver": "喪儀僧道祭席耗銀數千兩",
      "result": "官哥夭折、瓶兒病逝，全書由盛轉衰大關目",
      "keyPersonIds": [
        "p1",
        "p7",
        "p6",
        "p11",
        "p2"
      ]
    },
    {
      "id": "af17",
      "name": "赴東京賀壽晉升理刑正千戶",
      "kind": "銀兩交易",
      "owlClass": "Transaction",
      "chapter": 70,
      "placeIds": [
        "pl2",
        "pl26"
      ],
      "silver": "進京送禮盤纏逾千兩",
      "result": "西門慶升任正千戶，結交朱勔何永壽，勢焰極盛",
      "keyPersonIds": [
        "p1",
        "p36",
        "p37",
        "p40"
      ]
    },
    {
      "id": "af18",
      "name": "七十九回元宵連日宴樂與脫陽暴亡",
      "kind": "宴飲",
      "owlClass": "Banquet",
      "chapter": 79,
      "placeIds": [
        "pl17",
        "pl23"
      ],
      "silver": "連日酒席與喪葬開支",
      "result": "西門慶三十三歲暴亡，同日遺腹子孝哥誕生",
      "keyPersonIds": [
        "p1",
        "p6",
        "p2",
        "p12"
      ]
    },
    {
      "id": "af19",
      "name": "張二官買補千戶缺・接盤西門舊業",
      "kind": "銀兩交易",
      "owlClass": "Transaction",
      "chapter": 80,
      "placeIds": [
        "pl1"
      ],
      "silver": "花銀買補官缺並納李嬌兒",
      "result": "應伯爵轉投張二官，世態炎涼畢現",
      "keyPersonIds": [
        "p73",
        "p27",
        "p3"
      ]
    },
    {
      "id": "af20",
      "name": "武松歸清河殺嫂祭兄案",
      "kind": "官司公案",
      "owlClass": "Litigation",
      "chapter": 87,
      "placeIds": [
        "pl22",
        "pl1"
      ],
      "silver": "詐稱一百兩銀買娶金蓮",
      "result": "潘金蓮、王婆伏誅，武松上二龍山，血債得報",
      "keyPersonIds": [
        "p71",
        "p6",
        "p61"
      ]
    },
    {
      "id": "af21",
      "name": "陳經濟嚴州涉訟與臨清開大店",
      "kind": "官司公案",
      "owlClass": "Litigation",
      "chapter": 92,
      "placeIds": [
        "pl15",
        "pl4"
      ],
      "silver": "敗盡家資・借貸開張",
      "result": "陳經濟徹底淪落，終在守備府為張勝所殺",
      "keyPersonIds": [
        "p9",
        "p4",
        "p75",
        "p8"
      ]
    },
    {
      "id": "af22",
      "name": "靖康戰亂・永福寺普淨超度與孝哥出家",
      "kind": "宴飲",
      "owlClass": "Banquet",
      "chapter": 100,
      "placeIds": [
        "pl34",
        "pl1"
      ],
      "silver": "家產交與玳安（西門安）承襲",
      "result": "普淨幻化點醒吳月娘，孝哥出家，百回歸於空幻",
      "keyPersonIds": [
        "p2",
        "p12",
        "p68",
        "p13"
      ]
    }
  ]
};
