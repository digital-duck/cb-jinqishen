# Model comparison 1: quotations attached to cited works

Quotations that sit in the same sentence as a 《》 title, from the Chinese college pages of `claude-sonnet-5-5` and `claude-opus-5-6` (every chapter that has pages for the model: `claude-sonnet-5-5` covers book-1 to book-3, `claude-opus-5-6` only food ch02, ch05, breath-form ch04, mind ch06).

For a TCM reader: mark each row **OK**, **paraphrase** (meaning right, wording not the original) or **wrong**. Rows are the model's own sentence, so check both the quoted words and who/what they are attributed to.

Extracted automatically from the HTML; a sentence with several titles appears under each. Not verified against sources.

Not citations, ignore: 《气》 (the title of the next book in the series) and the 《圣母经》 row (it names a study's subject, not a source the model quotes).

## 《素问》  (45)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | opus-5-6 | jing_food_ch02/spleen_stomach_system | “脾胃者，仓廪之官，五味出焉。” | 《素问·灵兰秘典论》说：“脾胃者，仓廪之官，五味出焉。”这句话以粮仓作比：粮食先入库，再加工、分配，供全身使用。 | |
| 2 | opus-5-6 | jing_food_ch02/spleen_transformation_transport | “饮入于胃，游溢精气，上输于脾，脾气散精，上归于肺。” | 《素问·经脉别论》这样描述饮食的去向：“饮入于胃，游溢精气，上输于脾，脾气散精，上归于肺。”意思是，水饮入胃后，精气满溢而出，向上输送到脾；脾再把精气布散开来，上送至肺。 | |
| 3 | opus-5-6 | jing_food_ch05/daily_nourishing_shiyang | “谷肉果菜，食养尽之，无使过之，伤其正也。” | 《素问·五常政大论》说：“谷肉果菜，食养尽之，无使过之，伤其正也。”这句话原本讲的是用药治病要有节制，余下的调养交给饮食。 | |
| 4 | opus-5-6 | jing_food_ch05/five_flavors_wuwei | “酸入肝，辛入肺，苦入心，咸入肾，甘入脾，是谓五入。” | 《素问·宣明五气》说：“酸入肝，辛入肺，苦入心，咸入肾，甘入脾，是谓五入。”这里的“脏”是中医的功能概念，不等同于解剖学上的器官。 | |
| 5 | opus-5-6 | jing_food_ch05/five_grains_wugu_weiyang | “五谷为养” “毒药攻邪，五谷为养，五果为助，五畜为益，五菜为充，气味合而服之，以补精益气。” “毒药” | “五谷为养”出自《素问·藏气法时论》：“毒药攻邪，五谷为养，五果为助，五畜为益，五菜为充，气味合而服之，以补精益气。”这里的“毒药”泛指药性峻烈、用来治病的药物，不专指有毒之物。 | |
| 6 | opus-5-6 | jing_food_ch05/food_medicine_continuum_yaoshi_tongyuan | “毒药攻邪” “五谷为养” “毒药” | 《素问·藏气法时论》以“毒药攻邪”与“五谷为养”对举，这里的“毒药”泛指偏性较强的药物。 | |
| 7 | opus-5-6 | jing_food_ch05/food_medicine_continuum_yaoshi_tongyuan | “谷肉果菜，食养尽之，无使过之，伤其正也。” | 《素问·五常政大论》主张治病不必用尽药力，余下的靠饮食调养：“谷肉果菜，食养尽之，无使过之，伤其正也。” | |
| 8 | opus-5-6 | jing_food_ch05/food_tonifying_shibu | “形不足者，温之以气；精不足者，补之以味。” “药补不如食补” | 《素问·阴阳应象大论》说：“形不足者，温之以气；精不足者，补之以味。”俗话也说“药补不如食补”。 | |
| 9 | opus-5-6 | jing_food_ch05/food_tonifying_shibu | “无盛盛，无虚虚” | 他并无虚象，不必进补；《素问·五常政大论》告诫“无盛盛，无虚虚”，即不要让有余的更有余、不足的更不足。 | |
| 10 | opus-5-6 | jing_food_ch05/four_natures_siqi | “寒者热之，热者寒之” | 《素问·至真要大论》提出“寒者热之，热者寒之”，意思是寒证用温热的方法调理，热证用寒凉的方法调理。 | |
| 11 | opus-5-6 | jing_food_ch05/seasonal_eating | “春夏养阳，秋冬养阴，以从其根。” | 《素问·四气调神大论》说：“春夏养阳，秋冬养阴，以从其根。”中医认为，春季宜清淡鲜嫩，夏季宜清热补水，长夏宜健脾祛湿，秋季宜润燥，冬季宜温养。 | |
| 12 | opus-5-6 | jing_food_ch05/yin_yang | “寒者热之，热者寒之。” “据偏纠偏” | 《素问·至真要大论》说：“寒者热之，热者寒之。”意思是先判断偏向，再用性质相反的食物或方法去纠正，即“据偏纠偏”。 | |
| 13 | opus-5-6 | qi_breath_form_ch04/daoyin_tradition | “吹呴呼吸，吐故纳新，熊经鸟申” “道引之士” “其治宜导引按跷” | 时期材料内容战国《庄子·刻意》“吹呴呼吸，吐故纳新，熊经鸟申”，称“道引之士”所好西汉早期长沙马王堆汉墓《导引图》帛画，绘有四十余个人物的动作汉代前后《素问·异法方宜论》“其治宜导引按跷”，列为治疗方法东汉末华佗五禽戏仿虎、鹿、熊、猿、鸟宋代以后八段锦八节动作，便于记忆和传习 | |
| 14 | opus-5-6 | qi_breath_form_ch04/form6_touch_toes | “腰者，肾之府。” | 《素问·脉要精微论》说：“腰者，肾之府。”意思是腰是肾所居之处，腰部的状态可以反映肾的盛衰。 | |
| 15 | sonnet-5-5 | jing_food_ch01/balanced_plate | “五谷为养……五菜为充” | 《素问·脏气法时论》有“五谷为养……五菜为充”的说法，中医认为以谷类为饮食的主体，蔬菜起补充作用。 | |
| 16 | sonnet-5-5 | jing_food_ch01/essence_jing | “精不足者，补之以味” | 《素问·阴阳应象大论》说“精不足者，补之以味”，意思是精的亏虚要靠有滋味的饮食来补养。 | |
| 17 | sonnet-5-5 | jing_food_ch01/material_exchange_model | “五谷为养，五果为助，五畜为益，五菜为充，气味合而服之，以补精益气。” “补精益气” | 《素问·藏气法时论》说：“五谷为养，五果为助，五畜为益，五菜为充，气味合而服之，以补精益气。”这句话把日常饮食与“补精益气”直接联系起来。 | |
| 18 | sonnet-5-5 | jing_food_ch02/spleen_stomach_system | “脾胃者,仓廪之官,五味出焉。” | 《素问·灵兰秘典论》说:“脾胃者,仓廪之官,五味出焉。”仓廪即粮仓。 | |
| 19 | sonnet-5-5 | jing_food_ch02/spleen_transformation_transport | “饮入于胃,游溢精气,上输于脾,脾气散精,上归于肺。” | 《素问·经脉别论》写道:“饮入于胃,游溢精气,上输于脾,脾气散精,上归于肺。”按这段话,饮食精微的流向可以整理为: | |
| 20 | sonnet-5-5 | jing_food_ch03/emotional_eating | “在志为思，思伤脾” | 《素问·阴阳应象大论》说脾“在志为思，思伤脾”。 | |
| 21 | sonnet-5-5 | jing_food_ch04/five_grains_wugu_weiyang | “毒药攻邪，五谷为养，五果为助，五畜为益，五菜为充，气味合而服之，以补精益气。” “毒药” “五谷为养” | 《素问·藏气法时论》说：“毒药攻邪，五谷为养，五果为助，五畜为益，五菜为充，气味合而服之，以补精益气。”逐句来看：“毒药”泛指治病的药物，用来攻邪，是短期手段；“五谷为养”则是日常的根本。 | |
| 22 | sonnet-5-5 | jing_food_ch04/rich_greasy_foods_feigan_houwei | “此人必数食甘美而多肥也，肥者令人内热，甘者令人中满，故其气上溢，转为消渴。” | 《素问·奇病论》论脾瘅：“此人必数食甘美而多肥也，肥者令人内热，甘者令人中满，故其气上溢，转为消渴。”意思是：常吃甜美肥腻的食物，油腻使人内热，甜味使人脘腹胀满；这种状态向上蔓延，口中发甜，日久可发展为消渴，即以口渴多饮、多食、多尿、消瘦为特征的病证。 | |
| 23 | sonnet-5-5 | jing_food_ch04/rich_greasy_foods_feigan_houwei | “高梁之变，足生大丁” “高梁” | 《素问·生气通天论》也说“高梁之变，足生大丁”，“高梁”即膏粱，指精细油腻的饮食，意为饮食过于厚腻，可引发疮疡痈肿。 | |
| 24 | sonnet-5-5 | jing_food_ch05/five_flavors_wuwei | “酸入肝，辛入肺，苦入心，咸入肾，甘入脾，是谓五入。” | 《素问·宣明五气》说：“酸入肝，辛入肺，苦入心，咸入肾，甘入脾，是谓五入。”各味的功用概括为：酸收、苦降（泄）、甘补（缓）、辛散、咸软。 | |
| 25 | sonnet-5-5 | jing_food_ch05/five_grains_wugu_weiyang | “毒药攻邪,五谷为养,五果为助,五畜为益,五菜为充,气味合而服之,以补精益气。” “毒药攻邪” | 《素问·藏气法时论》说:“毒药攻邪,五谷为养,五果为助,五畜为益,五菜为充,气味合而服之,以补精益气。”中医(TCM)认为,这段话把“药”和“食”分成两种任务:药物性偏,用来对付特定的病邪,所以称“毒药攻邪”;日常饮食则负责长期供养身体,以谷类为主食(“养”),水果、肉类、蔬菜依次起辅助、补益、充实的作用(“助”“益”“充”)。 | |
| 26 | sonnet-5-5 | jing_food_ch05/food_tonifying_shibu | “形不足者，温之以气；精不足者，补之以味。” “药补不如食补” | 《素问·阴阳应象大论》说：“形不足者，温之以气；精不足者，补之以味。”俗话也说“药补不如食补”。 | |
| 27 | sonnet-5-5 | jing_food_ch05/food_tonifying_shibu | “无盛盛，无虚虚” | 《素问·五常政大论》告诫“无盛盛，无虚虚”，意思是不要把本已有余的再加重，也不要让本已不足的更加耗损。 | |
| 28 | sonnet-5-5 | jing_food_ch05/four_natures_siqi | “寒者热之，热者寒之。” | 《素问·至真要大论》说：“寒者热之，热者寒之。”意思是，偏寒的状态用温热的东西来调，偏热的状态用寒凉的东西来调。 | |
| 29 | sonnet-5-5 | jing_food_ch05/seasonal_eating | “春夏养阳，秋冬养阴，以从其根。” | 中医（Traditional Chinese Medicine，TCM）认为，人与自然气候相应，《素问·四气调神大论》说：“春夏养阳，秋冬养阴，以从其根。”按这一思路，春天宜清淡新鲜，夏天宜清凉解暑、补充水分，秋天宜滋润，冬天宜温热滋补。 | |
| 30 | sonnet-5-5 | jing_food_ch05/yin_yang | “寒者热之，热者寒之” | 《素问·至真要大论》提出“寒者热之，热者寒之”，即：寒的表现用温热的方法对治，热的表现用寒凉的方法对治。 | |
| 31 | sonnet-5-5 | jing_food_ch06/daily_mindful_meal_plan | “食饮有节，起居有常，不妄作劳。” | 《素问·上古天真论》说：“食饮有节，起居有常，不妄作劳。”这句话可以作为本书的总结，也是下一本书《气》的起点：饮食把后天的基础打稳，接下来才轮到呼吸与动功。 | |
| 32 | sonnet-5-5 | jing_food_ch06/digestive_load_pacing | “饮食自倍，肠胃乃伤。” | 《素问·痹论》说：“饮食自倍，肠胃乃伤。”中医认为，吃得比平常多一倍，肠胃就会受损。 | |
| 33 | sonnet-5-5 | qi_breath_form_ch01/emotions_move_qi | “百病生于气也，怒则气上，喜则气缓，悲则气消，恐则气下，寒则气收，炅则气泄，惊则气乱，劳则气耗，思则气结。” | 《素问·举痛论》写道：“百病生于气也，怒则气上，喜则气缓，悲则气消，恐则气下，寒则气收，炅则气泄，惊则气乱，劳则气耗，思则气结。”中医认为，强烈的情绪会改变“气”运行的方向和状态。 | |
| 34 | sonnet-5-5 | qi_breath_form_ch01/movement_of_qi_qiji | “出入废则神机化灭，升降息则气立孤危。” | 《素问·六微旨大论》说：“出入废则神机化灭，升降息则气立孤危。”意思是：出入停止，生命活动就会消失；升降停止，机体的稳定就难以维持。 | |
| 35 | sonnet-5-5 | qi_breath_form_ch04/daoyin_tradition | “其治宜导引按跷” | 《素问·异法方宜论》提到：“其治宜导引按跷”，说明在中医（TCM）理论中，导引与按摩一样，被视为治疗手段。 | |
| 36 | sonnet-5-5 | qi_breath_form_ch04/form4_look_back | “久视伤血，久卧伤气，久坐伤肉，久立伤骨，久行伤筋。” “五劳” | 《素问·宣明五气》中有一句话：“久视伤血，久卧伤气，久坐伤肉，久立伤骨，久行伤筋。”这五句常被称为“五劳”。 | |
| 37 | sonnet-5-5 | qi_breath_form_ch04/form4_look_back | “久视” “久坐” | 分析：按《素问》的说法，小林是“久视”加“久坐”。 | |
| 38 | sonnet-5-5 | qi_breath_form_ch04/form6_touch_toes | “腰者，肾之府。” | 《素问·脉要精微论》说：“腰者，肾之府。”中医据此把腰部的活动和肾联系起来。 | |
| 39 | sonnet-5-5 | qi_breath_form_ch06/time_of_day_and_season | “春夏养阳，秋冬养阴” | 《素问·四气调神大论》提出“春夏养阳，秋冬养阴”。 | |
| 40 | sonnet-5-5 | shen_mind_ch01/five_spirits_and_organs | “心藏神，肺藏魄，肝藏魂，脾藏意，肾藏志，是谓五脏所藏。” “五神” | 《素问·宣明五气》说：“心藏神，肺藏魄，肝藏魂，脾藏意，肾藏志，是谓五脏所藏。”这就是中医（Traditional Chinese Medicine，TCM）的“五神”说：TCM 把完整的精神生活分成五个侧面，各归一个脏系统。 | |
| 41 | sonnet-5-5 | shen_mind_ch01/form_spirit_unity | “故能形与神俱,而尽终其天年。” | 《素问·上古天真论》说:“故能形与神俱,而尽终其天年。”其中“俱”字是关键:身体和精神都在一起,同时在场,才算健康地生活。 | |
| 42 | sonnet-5-5 | shen_mind_ch01/heart_governs_spirit | “心者，君主之官也，神明出焉。” “所以任物者谓之心。” “任物” | 《素问·灵兰秘典论》说：“心者，君主之官也，神明出焉。”《灵枢·本神》说：“所以任物者谓之心。”“任物”的意思是接触事物并作出反应：感知外界、做出判断、给出应答。 | |
| 43 | sonnet-5-5 | shen_mind_ch01/spirit_kept_within | “恬淡虚无，真气从之，精神内守，病安从来。” | 精神内守出自《素问·上古天真论》：“恬淡虚无，真气从之，精神内守，病安从来。”它的意思是：心境安定、欲望有节，注意力就不必总被外物牵着走，可以留在自己身上。 | |
| 44 | sonnet-5-5 | shen_mind_ch02/attention_drain_haoshen | “久视伤血” | 《素问·宣明五气》说“久视伤血”，今天可以联系长时间盯着屏幕来理解。 | |
| 45 | sonnet-5-5 | shen_mind_ch02/five_emotions_five_organs | “怒伤肝” “喜伤心” “思伤脾” “忧伤肺” “恐伤肾” “以情胜情” “悲胜怒” “恐胜喜” | 《素问·阴阳应象大论》有“怒伤肝”“喜伤心”“思伤脾”“忧伤肺”“恐伤肾”之说，又提出“以情胜情”，例如“悲胜怒”“恐胜喜”。 | |

## 《庄子》  (6)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | opus-5-6 | qi_breath_form_ch04/daoyin_tradition | “吹呴呼吸，吐故纳新，熊经鸟申” “道引之士” “其治宜导引按跷” | 时期材料内容战国《庄子·刻意》“吹呴呼吸，吐故纳新，熊经鸟申”，称“道引之士”所好西汉早期长沙马王堆汉墓《导引图》帛画，绘有四十余个人物的动作汉代前后《素问·异法方宜论》“其治宜导引按跷”，列为治疗方法东汉末华佗五禽戏仿虎、鹿、熊、猿、鸟宋代以后八段锦八节动作，便于记忆和传习 | |
| 2 | opus-5-6 | shen_mind_ch06/heaven_and_human_as_one | “天地与我并生，而万物与我为一。” “民吾同胞，物吾与也。” | 传统代表说法侧重道家《庄子·齐物论》：“天地与我并生，而万物与我为一。”破除物我、彼此的分别儒家张载《西铭》：“民吾同胞，物吾与也。”仁爱与责任佛家缘起之说万物相依，没有孤立的“我” | |
| 3 | sonnet-5-5 | qi_breath_form_ch02/lung_governs_kidney_receives | “真人之息以踵，众人之息以喉。” | 《庄子·大宗师》说：“真人之息以踵，众人之息以喉。”最后一句不是说脚跟能呼吸，而是形容气息深沉、意念落在下方，与喉部的浅促呼吸相对。 | |
| 4 | sonnet-5-5 | qi_breath_form_ch02/tuna_breathing_tradition | “吹呴呼吸，吐故纳新，熊经鸟申，为寿而已矣。” | 《庄子·刻意》写道：“吹呴呼吸，吐故纳新，熊经鸟申，为寿而已矣。”这里把呼吸与肢体伸展并列，都归入养生的做法。 | |
| 5 | sonnet-5-5 | qi_breath_form_ch04/daoyin_tradition | “吹呴呼吸，吐故纳新，熊经鸟申，为寿而已矣。此道引之士，养形之人，彭祖寿考者之所好也。” “养形” | 《庄子·刻意》写道：“吹呴呼吸，吐故纳新，熊经鸟申，为寿而已矣。此道引之士，养形之人，彭祖寿考者之所好也。”这里已经包含呼吸、模仿动物的动作和“养形”的目的。 | |
| 6 | sonnet-5-5 | shen_mind_ch06/heaven_and_human_as_one | “天地与我并生，而万物与我为一。” | 《庄子·齐物论》说：“天地与我并生，而万物与我为一。”这里的“一”是放下人与物、彼此与我之间的界限。 | |

## 《灵枢》  (4)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | sonnet-5-5 | qi_breath_form_ch01/meridian_jingluo | “经脉者，所以行血气而营阴阳，濡筋骨，利关节者也。” | 《灵枢·本藏》说：“经脉者，所以行血气而营阴阳，濡筋骨，利关节者也。” | |
| 2 | sonnet-5-5 | qi_breath_form_ch05/yongquan_point | “肾出于涌泉。” “泉水涌出” | 《灵枢·本输》说：“肾出于涌泉。”名称取“泉水涌出”之意。 | |
| 3 | sonnet-5-5 | shen_mind_ch01/heart_governs_spirit | “心者，君主之官也，神明出焉。” “所以任物者谓之心。” “任物” | 《素问·灵兰秘典论》说：“心者，君主之官也，神明出焉。”《灵枢·本神》说：“所以任物者谓之心。”“任物”的意思是接触事物并作出反应：感知外界、做出判断、给出应答。 | |
| 4 | sonnet-5-5 | shen_mind_ch01/three_treasures_sanbao | “故生之来谓之精，两精相搏谓之神。” | 《灵枢·本神》说：“故生之来谓之精，两精相搏谓之神。”意思是神以精气为基础，不是凭空而有。 | |

## 《千金要方》  (3)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | opus-5-6 | jing_food_ch02/mastication | “美食须熟嚼，生食不粗吞。” | 唐代孙思邈《千金要方·养性》录有歌诀：“美食须熟嚼，生食不粗吞。”意思是，吃东西要充分嚼细，不要囫囵吞下。 | |
| 2 | sonnet-5-5 | jing_food_ch02/mastication | “美食须熟嚼,生食不粗吞。” | 孙思邈《千金要方·养性》录有歌诀:“美食须熟嚼,生食不粗吞。”这句话说的是:再好的食物,也要嚼碎了再咽。 | |
| 3 | sonnet-5-5 | jing_food_ch05/food_therapy_shiliao | “夫为医者，当须先洞晓病源，知其所犯，以食治之；食疗不愈，然后命药。药性刚烈，犹若御兵。” | 唐代医家孙思邈在《千金要方·食治》中写道：“夫为医者，当须先洞晓病源，知其所犯，以食治之；食疗不愈，然后命药。药性刚烈，犹若御兵。” | |

## 《孟子》  (3)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | opus-5-6 | shen_mind_ch06/practice_without_grasping | “勿忘勿助” “必有事焉而勿正，心勿忘，勿助长也。” | “勿忘勿助”出自《孟子·公孙丑上》：“必有事焉而勿正，心勿忘，勿助长也。”孟子原本谈的是培养浩然之气，后来的静坐、导引等养生练习也常借用这句话。 | |
| 2 | sonnet-5-5 | shen_mind_ch04/dullness_and_scattering | “学问之道无他，求其放心而已矣。” “放心” “放下心来” | 《孟子·告子上》说：“学问之道无他，求其放心而已矣。”这里的“放心”指走失的心，不是“放下心来”。 | |
| 3 | sonnet-5-5 | shen_mind_ch06/practice_without_grasping | “必有事焉而勿正，心勿忘，勿助长也。” | 《孟子·公孙丑上》说：“必有事焉而勿正，心勿忘，勿助长也。”意思是：要持续做这件事，不要把眼前的结果当作目标去盯着；心里不要忘记它，也不要硬去催它长。 | |

## 《难经》  (2)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | sonnet-5-5 | qi_breath_form_ch02/lung_governs_kidney_receives | “呼出心与肺，吸入肾与肝。” “呼吸之门” | 《难经·四难》说：“呼出心与肺，吸入肾与肝。”《难经·八难》称肾间动气为“呼吸之门”。 | |
| 2 | sonnet-5-5 | qi_breath_form_ch05/peripheral_thermal_balance | “人头者，诸阳之会也。” | 《难经·四十七难》说：“人头者，诸阳之会也。”中医认为头是阳气汇聚之处，所以宜清凉；脚在身体最下方，离心脏最远，所以宜温暖。 | |

## 《传习录》  (2)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | opus-5-6 | shen_mind_ch06/stillness_in_daily_life | “人须在事上磨，方立得住，方能静亦定，动亦定。” | 王阳明《传习录》说：“人须在事上磨，方立得住，方能静亦定，动亦定。”独自静坐时觉得很好，一遇事便不同，所以要在事上练。 | |
| 2 | sonnet-5-5 | shen_mind_ch06/stillness_in_daily_life | “人须在事上磨，方立得住，方能静亦定，动亦定。” | 王阳明在《传习录》中说：“人须在事上磨，方立得住，方能静亦定，动亦定。”意思是，静时觉得好，遇事便可能全变了样，所以要在事上练。 | |

## 《伤寒论》  (2)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | opus-5-6 | jing_food_ch05/medicinal_congee_and_soups | “啜热稀粥一升余，以助药力” | 张仲景《伤寒论》在桂枝汤方后嘱咐“啜热稀粥一升余，以助药力”，可见粥很早就用来配合服药。 | |
| 2 | sonnet-5-5 | jing_food_ch05/medicinal_congee_and_soups | “啜热稀粥一升余，以助药力” | 在中医（Traditional Chinese Medicine，TCM）里，粥还常与治疗配合：张仲景《伤寒论》桂枝汤方后嘱“啜热稀粥一升余，以助药力”，可见粥早已用来辅助用药。 | |

## 《气》  (2)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | sonnet-5-5 | jing_food_ch06/daily_mindful_meal_plan | “培元” | 在中医（TCM）中，这样的日常饮食被称为“培元”：养护后天之本，补益“精”，为下一本书《气》中的呼吸与动功打下基础。 | |
| 2 | sonnet-5-5 | jing_food_ch06/daily_mindful_meal_plan | “食饮有节，起居有常，不妄作劳。” | 《素问·上古天真论》说：“食饮有节，起居有常，不妄作劳。”这句话可以作为本书的总结，也是下一本书《气》的起点：饮食把后天的基础打稳，接下来才轮到呼吸与动功。 | |

## 《老子》  (2)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | opus-5-6 | shen_mind_ch06/heaven_and_human_as_one | “载营魄抱一，能无离乎？” | 《老子》第十章问：“载营魄抱一，能无离乎？”大意是：形体与精神相守为一，能不分离吗？ | |
| 2 | sonnet-5-5 | shen_mind_ch06/heaven_and_human_as_one | “载营魄抱一，能无离乎？” | 《老子》第十章问：“载营魄抱一，能无离乎？”大意是，身与心合抱为一，能不分离吗？ | |

## 《西铭》  (2)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | opus-5-6 | shen_mind_ch06/heaven_and_human_as_one | “天地与我并生，而万物与我为一。” “民吾同胞，物吾与也。” | 传统代表说法侧重道家《庄子·齐物论》：“天地与我并生，而万物与我为一。”破除物我、彼此的分别儒家张载《西铭》：“民吾同胞，物吾与也。”仁爱与责任佛家缘起之说万物相依，没有孤立的“我” | |
| 2 | sonnet-5-5 | shen_mind_ch06/heaven_and_human_as_one | “民吾同胞，物吾与也。” | 张载《西铭》说：“民吾同胞，物吾与也。”意思是百姓是我的同胞，万物是我的同伴，所以我对他们负有责任。 | |

## 《中国居民膳食指南》  (1)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | sonnet-5-5 | jing_food_ch04/five_grains_wugu_weiyang | “食物多样，谷类为主” | 《中国居民膳食指南》提倡“食物多样，谷类为主”，并鼓励吃全谷物和杂豆。 | |

## 《佛说阿弥陀经》  (1)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | sonnet-5-5 | shen_mind_ch05/nianfo_chant | “执持名号，若一日……若七日，一心不乱。” | 《佛说阿弥陀经》说：“执持名号，若一日……若七日，一心不乱。”因此，念佛不能简化为计数工具。 | |

## 《修习止观坐禅法要》  (1)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | sonnet-5-5 | shen_mind_ch03/four_breath_qualities | “息有四种相：一风、二喘、三气、四息。” | 隋代天台宗智顗（6世纪）在《修习止观坐禅法要》（又称《童蒙止观》）中说：“息有四种相：一风、二喘、三气、四息。”前三种是不调相，只有第四种是调相。 | |

## 《六妙法门》  (1)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | sonnet-5-5 | shen_mind_ch05/breath_counting_shuxi | “一数、二随、三止、四观、五还、六净。” | 智顗《六妙法门》列出六个次第：“一数、二随、三止、四观、五还、六净。”本节只讲前两步：数与随。 | |

## 《养性延命录》  (1)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | sonnet-5-5 | qi_breath_form_ch02/tuna_breathing_tradition | “内气有一，吐气有六。内气一者，谓吸也；吐气六者，谓吹、呼、唏、呵、嘘、呬。” | 《养性延命录》说：“内气有一，吐气有六。内气一者，谓吸也；吐气六者，谓吹、呼、唏、呵、嘘、呬。”也就是说，吸气只有一种，呼气却有六种发声。 | |

## 《后汉书》  (1)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | sonnet-5-5 | qi_breath_form_ch03/venous_and_lymph_return | “人体欲得劳动，但不当使极耳。动摇则谷气得销，血脉流通，病不得生，譬犹户枢，终不朽也。” “动摇则血脉流通” | 《后汉书·华佗传》记华佗语：“人体欲得劳动，但不当使极耳。动摇则谷气得销，血脉流通，病不得生，譬犹户枢，终不朽也。”这段话与上述做法有相通之处：“动摇则血脉流通”对应肌肉泵与呼吸泵的作用，门轴常转则不易朽坏，类似于常动的肢体不易积液。 | |

## 《圣母经》  (1)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | sonnet-5-5 | shen_mind_ch05/chant_and_breath_rhythm | “南无阿弥陀佛” | 它研究的是《圣母经》和一种瑜伽真言，并没有研究“南无阿弥陀佛”等其他诵念，所以不能直接把结论套用过去。 | |

## 《备急千金要方》  (1)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | sonnet-5-5 | jing_food_ch05/five_phase_meal_design | “食疗不愈，然后命药。” | 孙思邈在《备急千金要方》中说：“食疗不愈，然后命药。”意思是先用饮食，不见效再用药。 | |

## 《夷坚志》  (1)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | opus-5-6 | qi_breath_form_ch04/baduanjin_overview | “嘘吸按摩，行所谓八段锦者” | 南宋洪迈《夷坚志》乙志已有“嘘吸按摩，行所谓八段锦者”的记载。 | |

## 《导引图》  (1)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | opus-5-6 | qi_breath_form_ch04/daoyin_tradition | “吹呴呼吸，吐故纳新，熊经鸟申” “道引之士” “其治宜导引按跷” | 时期材料内容战国《庄子·刻意》“吹呴呼吸，吐故纳新，熊经鸟申”，称“道引之士”所好西汉早期长沙马王堆汉墓《导引图》帛画，绘有四十余个人物的动作汉代前后《素问·异法方宜论》“其治宜导引按跷”，列为治疗方法东汉末华佗五禽戏仿虎、鹿、熊、猿、鸟宋代以后八段锦八节动作，便于记忆和传习 | |

## 《礼记》  (1)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | sonnet-5-5 | shen_mind_ch04/knowing_where_to_stop | “知止而后有定,定而后能静,静而后能安,安而后能虑,虑而后能得。” | 《礼记·大学》说:“知止而后有定,定而后能静,静而后能安,安而后能虑,虑而后能得。”“止”是知道自己该停在哪里,也就是明确目标和分寸。 | |

## 《童蒙止观》  (1)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | sonnet-5-5 | shen_mind_ch03/four_breath_qualities | “息有四种相：一风、二喘、三气、四息。” | 隋代天台宗智顗（6世纪）在《修习止观坐禅法要》（又称《童蒙止观》）中说：“息有四种相：一风、二喘、三气、四息。”前三种是不调相，只有第四种是调相。 | |

## 《说文解字》  (1)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | sonnet-5-5 | shen_mind_ch03/xi_character_lens | “息，喘也。从心，从自，自亦声。” “自，鼻也。象鼻形。” | 《说文解字》：“息，喘也。从心，从自，自亦声。”又说：“自，鼻也。象鼻形。”按此，“自”最早画的是一只鼻子，“息”由“自”和“心”组成，表示气从鼻子出入，与胸中之心相连。 | |

## 《黄帝内经》  (1)

| # | Model | Page | Quoted | Sentence | Verdict |
|---|---|---|---|---|---|
| 1 | sonnet-5-5 | shen_mind_ch06/settling_before_sleep | “心肾相交” “阳入于阴” | 中医认为，人能入睡与“心肾相交”有关，即心火下降、肾水上济；《黄帝内经》中也有“阳入于阴”则寐的说法，意思是白天活跃的阳气到夜里收敛入内，人才能睡着。 | |

