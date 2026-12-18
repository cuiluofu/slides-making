---
marp: true
theme: qdu
paginate: true
---

<!-- 由 RULES v1 从 index.md 生成，不要手改 -->

<!-- _class: lead -->

# From a Wish to Working Software

## 许愿时代的软件工程

曲腾飞 · 人工智能课程汇报 · 2026-12-18

---

## 致谢

### 这次分享从哪里来

- 整理自我学习南京大学蒋炎岩老师《生成式软件工程》（2026）课程的收获
- 课程主页：[https://jyywiki.cn/GSE/2026/](https://jyywiki.cn/GSE/2026/)，感兴趣的同学可以自己去学

---

## 今天想说的一句话

![bg right:33%](img/59b5e006-Tesla_auto_bots.jpg)

### 原型便宜了，产品依然难

# Prototype is cheap, but the product is hard.

- **原型**：第一次把正常路径走通
- **产品**：在约束和变化之下，一直能用、能改、能说清楚为什么对

* _✦ 先现场做一个原型，再看从原型到产品还差什么_

###### 改写自 Elon Musk 推文（2021-05-03）："Prototypes are easy, production is hard."（[报道](https://benzinga.com/z/20917148)）
###### 图源：特斯拉弗里蒙特工厂里装配 Model S 的机器人，Wikimedia Commons（Tesla auto bots.jpg）

---

## 许个愿吧！

### 快期末了，我就像平时一样随口许个愿

> 帮我写一个Python程序，给我排期末考前的复习计划。四门课：人工智能、算法设计与分析、离散数学、大学英语。离散数学下周二就考了，其他几门在后面。我上午有时候要去实验室，周三晚上要打球，周五下午有体育课。算法我最差，英语基本不用复习但要保持手感。每天别排太满，我晚上效率低。结果生成一个网页，用日历的样子显示……

---

## 许个愿吧！

### 交给 DeepSeek，现场去搓

![bg right:36%](img/1bcfa115-Yushima_tenmangu_ema.jpg)

```bash
./demo.sh wish
```

- 终端里会实时滚动 DeepSeek 的**思考链**
- [打开备份页面](file:///home/franklin/projects/wish-agent/act1/backup/page.html)

###### 图源：东京汤岛天满宫，考生挂满的绘马，Wikimedia Commons（作者 Ph0kin）

<!-- 讲：切到终端运行。思考链滚动时切回下一页，带大家找愿望里的模糊处。
翻车：3 分钟没结果或报错 → Ctrl+C → ./demo.sh backup，并说明"这是昨晚同一个愿望的存档"。 -->

---

## 它在想的时候，我们也想一想

### 这个愿望里，有多少事我其实没说清楚？

- 离散数学"下周二"考：今天是哪天？
- "其他几门在后面"：具体哪天？
- "上午有时候去实验室"：哪几天？
- "别排太满""晚上效率低"：每天几小时？晚上还排不排？

* _✦ 还有一条我根本没说出口：考完的科目就不用再复习了_

---

## 完成了

### 网页像模像样，先看三个地方

![bg right:45%](img/mvp.png)

- 日历、统计、倒计时，全都有
- 考试日期是从哪来的？
- 考完的科目还在复习吗？
- 周五下午的体育课避开了吗？

###### 图源：今晚彩排时 DeepSeek 生成的页面截图

<!-- 讲：浏览器应该已经自动打开了。打不开就在 VS Code 里打开 act1/latest/page.html，或者点前面的备份链接。 -->

---

<!-- _class: lead -->

# ？

---

## 它替你做了决定

### 从思考链里，把"自作主张"挑出来

```bash
./demo.sh think
```

- 想展开就在 VS Code 打开 `act1/latest/reasoning.md`，Ctrl+F 搜"算了"
- 每一个"算了，就这样吧"，都是**本该问我**的地方

* _✦ 模型不笨，它只是替我补齐了我没说出口的决定_

<!-- 讲：念两三条黄色高亮的句子。翻车：./demo.sh think act1/backup -->

---

## 原型与产品之间

### 两分钟，原型就有了。从原型到产品，还差这些

| | 原型（刚才两分钟搓的） | 产品（能交给同学用的） |
|---|---|---|
| 要什么 | 它替我猜 | 问清楚，写成数据 |
| 对不对 | 看着像 | 有检查，违规就标红 |
| 需求变了 | 重新许愿，从头再来 | 改一处，检查告诉你哪里坏了 |

* _✦ 这三行，就是接下来的三道坎_

---

## 第一道坎：说清楚要什么

### 软件是现实过程在信息世界里的有损投影

![w:880](img/gap.svg)

###### 图源：作者绘制

* _✦ 每一步都在作决定，没确认过的决定会让结果偏离意图_

---

## 程序员负责什么

### 把三类信息分开、管住

- **已经决定的**：写成数据，比如考试时间、不可用时段
- **明确禁止的**：写成规则，比如考完不复习、一个时段只排一门
- **还没决定的**：去问人，不要"算了"

```bash
./demo.sh facts
```

---

## 反面例子：写了规格，没人检查

### 1999 年，NASA 火星气候探测器失联

![bg right:33%](img/498dcafc-Mars_Climate_Orbiter_2.jpg)

- 接口规格写明：推力数据用公制单位**牛·秒**
- 地面软件交出来的却是英制的**磅·秒**
- 规格写了，实现没遵守，也没有人检查两边对不对得上

* _✦ 一份写在文档里、却没人去检查的规格，跟没写差不多_

###### 原始报告：[NASA 火星气候探测器事故调查委员会第一阶段报告（1999）](https://discovery.larc.nasa.gov/PDF_FILES/MCO_report_2.pdf)
###### 图源：火星气候探测器艺术图，NASA/JPL/Corby Waste，Wikimedia Commons（公有领域）

<!-- 讲：探测器进入火星轨道时高度远低于计划，被大气摧毁。 -->

---

## 第二道坎：能被检查

### 分解本质复杂性，消掉附带复杂性

- **本质复杂性**：考试有先后、时段有容量，换成纸笔排也躲不掉
- **附带复杂性**：统计写死在页面里，改一处就要手动同步好几处

* _✦ 事实只存一份，统计、页面、检查结果都由它算出来_

---

## 第二道坎：能被检查

### 数据只有一份，其余都是算出来的

![w:880](img/pipeline.svg)

###### 图源：作者绘制

---

## 检查器：把规格变成代码

### "考完不复习"，在检查器里就是两行

```python
if pos[k] >= pos[exam[s["course"]]]:
    flag(f"{s['course']}在考试之后还在复习", k)
```

```bash
./demo.sh bad     # 浏览器 F5：红格出现
./demo.sh good    # 浏览器 F5：全绿
```

* _✦ 肉眼看不出的错，交给检查器尽早暴露_

<!-- 讲：上台前先 ./demo.sh page 打开 web/index.html，之后每步只按 F5。 -->

---

## 检查器：把规格变成代码

### 检查器标出来的样子（现场演示过可以跳过）

![w:1000](img/check_bad.png)

###### 图源：本项目 render.py 的输出（input_v1 + plan_bad）

---

## 第三道坎：扛住变化

### 需求变了：周三晚上我要去打球

```bash
./demo.sh change   # 浏览器 F5：标红两处
./demo.sh fixed    # 浏览器 F5：全绿
```

```diff
+    {"day": "周三", "slot": "晚上", "reason": "打球"},
```

* _✦ 计划重排是本质复杂性；统计不用手动同步，附带复杂性被架构消掉了_

---

## 第三道坎：扛住变化

### 需求一变，旧计划被标红（现场演示过可以跳过）

![w:1000](img/change_red.png)

###### 图源：本项目 render.py 的输出（input_v2 + plan_v1）

---

## 反面例子：技术债的利息

### 2012 年 8 月 1 日，美国做市商 Knight Capital

![bg right:32%](img/knight.svg)

- 2003 年就停用的旧功能 Power Peg 一直没删；新功能复用了当年开启它的**开关**
- 上线时 8 台服务器漏更新了 1 台，开关一开，旧代码醒了
- 45 分钟里，为处理 **212** 笔客户订单，发出了 **400 多万**笔订单，亏损超过 **4.6 亿美元**

* _✦ 没删的旧代码、复用的开关、没人复核的部署：平时看不见的债，需求一变就要还_

###### 原始通报：[美国 SEC 新闻稿 2013-222](https://www.sec.gov/news/press-release/2013-222)
###### 图源：作者绘制，数据来自美国 SEC 2013 年对 Knight Capital 的处罚通报

---

## 原来，这就是软件工程

### 这件事，六十年前就有人撞上了

- **1957**：Dijkstra 结婚登记，"程序员"还不被承认是一种职业，他只好填了"理论物理学家"
- **1960 年代**：想做的事越来越多，进度、成本、质量和维护越来越难控制，这叫**软件危机**
- **1968**：NATO 会议问：能不能像其他复杂工程一样，有组织、有依据地开发软件？**"软件工程"**这个名字由此而来

###### 原文：[Dijkstra，The Humble Programmer（EWD340，1972 图灵奖演讲）](https://www.cs.utexas.edu/~EWD/transcriptions/EWD03xx/EWD340.html) · [NATO 1968 软件工程会议报告](https://eprints.ncl.ac.uk/158767)

<!-- 讲：Dijkstra 的故事出自他 1972 年的图灵奖演讲 The Humble Programmer。 -->

---

## 原来，这就是软件工程

### 前人早就知道：原型只是开始

![bg right:32% vertical](img/c390625f-Apollo_Guidance_Computer_%28NASM%29.JPG)
![bg](img/cae42aa2-Waterfall_model.svg)

- **1969**：阿波罗 11 号登月时报出 1201、1202 警报，系统重启后恢复了关键任务，登月得以继续
- **1970**：Royce 画出了后来被称为"瀑布模型"的图，紧接着却说照这样推进风险很大，建议 **"do it twice"**：先做一个试验性系统
- 以前写代码贵、返工更贵，所以说"**软件不软**"；今天原型便宜了，难处只是挪了位置

* _✦ 正确不只是算法算对，还包括出了意外怎么办、需求变了怎么办_

###### 原文：[阿波罗 11 号 1201/1202 警报（NASA 月面日志）](https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.1201-pa.html) · [Royce，Managing the Development of Large Software Systems（1970）](https://faculty.washington.edu/hazeline/misc/reserve/royce_waterfall.pdf)
###### 图源：上为阿波罗导航计算机的显示键盘（DSKY），美国国家航空航天博物馆藏，Wikimedia Commons（作者 Tamorlan）；下为后人整理的瀑布模型示意，Wikimedia Commons（作者 Peter Kemp / Paul Smith）

---

## 原来，这就是软件工程

### 给它一个定义

> 在成本、时间等约束下，怎样把人的意图变成可以工作、可以运行和维护的软件系统。（蒋炎岩，GSE 2026 讲义）

###### 原文：[《生成式软件工程》第 5 讲：软件工程的来龙去脉](https://jyywiki.cn/GSE/2026/lect5.md)

* _✦ 今天的三道坎：说清楚、能检查、扛变化，说的就是这件事_

---

## 结语

### 回到开头那句话

- **Prototype is cheap, but the product is hard.**
- 原型这一侧，交给许愿
- 产品这一侧：要什么、不要什么、哪些还没想好，怎么检查，怎么扛住变化，仍然是**程序员的责任**

**谢谢！……还有一个彩蛋**

---

## 彩蛋：一根用了五十年的管子

### 1964 年的一个比喻，1973 年的一条规则

![bg right:38%](img/1709281c-Pipeline.svg)

- 1964 年，McIlroy 在备忘录里写：程序应该能像**花园水管**一样接起来
- 1973 年，管道进入 Unix 第三版
- 它只定了一条规则：前一个程序的输出，就是后一个程序的输入

###### 原文：[McIlroy 1964 年备忘录（Dennis Ritchie 的介绍页）](https://www.nokia.com/bell-labs/about/dennis-m-ritchie/mdmpipe.html) · [管道的起源（Unix 口述史）](https://dspinellis.github.io/oral-history-of-unix/frs122/unixhist/tools.htm)
###### 图源：Unix 管道与标准流示意，Wikimedia Commons（作者 XcepticZP、TuukkaH）

---

## 彩蛋：一根用了五十年的管子

### 彩蛋：1973 年的接口，接上 2026 年的 AI Agent

```bash
man tar | codex exec "用三句话告诉我怎么解压 .tar.gz"
```

- 中间需求变了无数次，这根管子还在

* _✦ 好的架构设计的不是一个答案，而是一片能继续生长的空间_

###### 文档：[Codex 非交互模式（管道输入）](https://developers.openai.com/codex/noninteractive)

<!-- 讲：codex 跑不通就换成 man tar | head -20，照样能讲"管道还在"。 -->

**（真的）谢谢！**

---

## 参考资料

### 文中提到的原始资料（不讲，备查）

- 蒋炎岩，《生成式软件工程》2026：[课程主页](https://jyywiki.cn/GSE/2026/) · [第 5 讲](https://jyywiki.cn/GSE/2026/lect5.md)
- Dijkstra，[The Humble Programmer（EWD340, 1972）](https://www.cs.utexas.edu/~EWD/transcriptions/EWD03xx/EWD340.html)
- Naur & Randell 编，[Software Engineering: NATO 1968 会议报告](https://eprints.ncl.ac.uk/158767)（[PDF](https://www.scrummanager.com/files/nato1968e.pdf)）
- Royce，[Managing the Development of Large Software Systems（1970）](https://faculty.washington.edu/hazeline/misc/reserve/royce_waterfall.pdf)
- NASA，[Apollo 11 Program Alarms](https://www.nasa.gov/wp-content/uploads/static/history/alsj/a11/a11.1201-pa.html)
- NASA，[Mars Climate Orbiter Mishap Investigation Board Phase I Report（1999）](https://discovery.larc.nasa.gov/PDF_FILES/MCO_report_2.pdf)
- SEC，[Knight Capital 处罚通报新闻稿（2013）](https://www.sec.gov/news/press-release/2013-222)
- McIlroy，[1964 年备忘录（"garden hose"）](https://www.nokia.com/bell-labs/about/dennis-m-ritchie/mdmpipe.html) · [管道的起源](https://dspinellis.github.io/oral-history-of-unix/frs122/unixhist/tools.htm)
- OpenAI，[Codex 非交互模式](https://developers.openai.com/codex/noninteractive)
