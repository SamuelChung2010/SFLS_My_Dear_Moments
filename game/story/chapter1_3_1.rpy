## 来源：story/chapter1/1.3.1.md
## 校卡段使用重拍照片；餐厅对话沿用现有西餐厅照片。
label chapter1_3_1:

    scene chapter1 b_search with fade
    play music "audio/bgm/happy background music by Wu.ogg" fadeout 1.0 fadein 1.5 volume 0.6
    "开学几天后的中午，同学们陆续离开。我收拾好东西，却发现齐文昌还坐在座位上翻书包。"
    p "怎么了？不去吃饭？"
    b "……校卡找不到了。"
    scene chapter1 b_search_worried with dissolve
    p "早上出门带了吗？"
    b "嗯，应该带了。"
    p "两个人找快一点。"
    b "……那麻烦你了。"
    scene chapter1 b_search_desk with dissolve
    "书包夹层、桌洞、课本，都找过了。"
    scene chapter1 b_search_floor with dissolve
    "桌底也看了，还是没有。时间一点点过去。"
    scene chapter1 b_search_worried with dissolve
    p "你该不会落宿舍了吧？"
    b "应该不会……"
    p "等等，你外套找过没？"
    b "外套？"
    scene chapter1 b_pocket with dissolve
    "齐文昌摸了摸搭在椅背上的外套侧兜，动作突然停住。"
    scene chapter1 b_card_reveal with dissolve
    "他慢慢掏出一张校卡。"
    scene chapter1 b_card_held with dissolve
    p "……"
    scene chapter1 b_card_apology with dissolve
    b "……对不起，真的忘了。"
    p "下次先摸口袋。走吧，食堂估计吃不上了。"
    b "要不去西餐厅吧，我还没去过呢。"
    p "好啊，那咱们去体验一下。"
    scene chapter1 b_restaurant with fade
    "我们在西餐厅找了个靠窗的位置。等菜时，我注意到齐文昌书包上的苦力怕挂件。"
    p "诶，我看到你的挂件，你玩 Minecraft 吗？"
    b "当然。像素方块的硬核才是王道。"
    p "你那卡通画风根本没技巧！"
    scene chapter1 b_restaurant_laugh with dissolve
    "齐文昌眼睛一亮，身子不自觉往前倾了倾。"
    b "暗号对上了……你也是 MC 铁粉吗？"
    p "对啊，我玩了好几年了，我可是一战老兵！"
    b "哈哈哈哈，“战争结束了，兰博。”"
    scene chapter1 b_restaurant_talk with dissolve
    p "那你一般玩什么呢？我平时主要玩生存，偶尔也喜欢搞搞建筑。"
    b "我也喜欢生存，不过我更喜欢折腾红石。"
    p "红石？那你应该挺厉害的吧。"
    b "没有没有，就会做点简单的机器。"
    p "我之前有个存档，玩了好几天。"
    p "然后有一次，我在仓库门口整理东西，突然听到背后“嘶”的一声。"
    b "苦力怕？"
    p "对，还是两个连环炸，转头已经来不及了，直接给门口炸了个大坑，物资也没了。"
    b "哈哈哈，我也遇到过。"
    p "对对对！"
    b "那你遇到这种物资炸没了的时候会怎么做呢？"
    p "上转……不是，当然是找创哥理赔啊。"
    "齐文昌笑了起来。和之前不同，他似乎渐渐有了聊天的兴致。"
    b "对了，你玩过什么好玩的模组不？"
    "我们接着聊起模组、联机和整合包服务器，话比前几天加起来还多。"
    p "你平时话少，聊 MC 倒是挺能说。"
    b "……之前不知道聊什么。"
    p "我也差不多。"
    "饭菜上桌。"
    b "周末回家，要不要一起开生存档？"
    p "好啊。"
    b "嗯。"

    "一张校卡，让我发现了同桌的另一面。"
    $ b_affection += 1
    scene chapter1 teaching_square with fade
    "饭后回教室的路上，我们还在聊各自玩过的游戏。"

    return
